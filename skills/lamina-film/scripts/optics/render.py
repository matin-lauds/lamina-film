"""Render a selected plate at any normalized optical phase."""
from pathlib import Path
import numpy as np
import moderngl as gl
from .calibration import sample_at
from .exposures import lens
SHADERS = Path(__file__).resolve().parent / 'shots'
VERTEX="""#version 430 core
out vec2 v_uv;
void main(){
    vec2 pos=vec2((gl_VertexID<<1)&2,gl_VertexID&2);
    v_uv=pos;gl_Position=vec4(2.*pos-1.,0.,1.);
}
"""

def assign(program, **mapping):
    for key,value in mapping.items():
        if key in program:program[key].value=value

def raw_gl_tex(ctx,a,repeat=False,levels=True):
    a=np.ascontiguousarray(a)
    fmt={np.dtype('uint8'):'f1',np.dtype('float16'):'f2',np.dtype('float32'):'f4'}[a.dtype]
    tx=ctx.texture((a.shape[1],a.shape[0]),a.shape[-1] if a.ndim==3 else 1,a.tobytes(),dtype=fmt)
    tx.repeat_x=tx.repeat_y=repeat
    if levels:tx.build_mipmaps()
    return tx

class Film:
    def __init__(self,w,h,seed=86341):
        self.w,self.h=w,h
        try:
            self.ctx=ctx=gl.create_standalone_context(require=430)
        except Exception:
            self.ctx=ctx=gl.create_standalone_context(require=430,backend="egl")
        print(ctx.info['GL_RENDERER'],ctx.info['GL_VERSION'],f'{w}x{h}',flush=True)
        self.off=ctx.texture((w,h),4,dtype='f2')
        self.off.repeat_x=self.off.repeat_y=False
        self.buff=ctx.framebuffer([self.off])
        self.screen=ctx.framebuffer([ctx.texture((w,h),4,dtype='f1')])
        self.loaded={}
        self.postFX=self.program('finish')
        rng=np.random.default_rng(seed)
        self.noise=raw_gl_tex(ctx,rng.integers(0,256,(1024,1024,4),dtype='uint8'),True,False)
        data=rng.integers(0,256,(128,128,128),dtype='uint8')
        self.vol=ctx.texture3d((128,128,128),1,data.tobytes())
        self.data={}
        self.plate=None
        self.gen=None
        self.active=''
        self.reader=None

    def program(self,name):
        if name not in self.loaded:
            src=(SHADERS/(name+'.glsl')).read_text('utf8')
            for item in SHADERS.glob('*.inc'):
                tag='#include "'+item.name+'"'
                if tag in src:src=src.replace(tag,item.read_text('utf8'))
            if name!='finish':src=(SHADERS/'shared.glsl').read_text('utf8')+'\n#line 1\n'+src
            prog=self.ctx.program(vertex_shader=VERTEX,fragment_shader=src)
            vao=self.ctx.vertex_array(prog,[])
            self.loaded[name]=(prog,vao)
        return self.loaded[name]

    def frame(self,name,phase,exposure):
        i,start,f,look=sample_at(name,phase)
        u,look,emulsion=lens(name,f,start,phase,look)
        if name!=self.active:
            if self.gen is not None:self.gen.release()
            self.gen=None
            self.active=name
            if self.reader is not None:
                self.reader.release()
                self.reader=None
            if name in ('track','echo'):
                from .meter import Plate
                self.reader=Plate(name,self.ctx)
            from . import instruments
            self.gen=instruments.prepare(name,self.ctx,self.w,self.h)
        if self.gen is not None:
            self.plate=self.gen.get(f,u)
        else:self.plate=self.noise
        P,V=self.program(name)
        self.ctx.disable(gl.DEPTH_TEST|gl.BLEND|gl.CULL_FACE)
        self.buff.use()
        self.ctx.viewport=(0,0,self.w,self.h)
        self.noise.use(0)
        self.vol.use(1)
        self.plate.use(3)
        if name=='cotyledon':
            if 'frond' not in self.data:
                from . import vascular
                self.data['frond']=raw_gl_tex(self.ctx,vascular.draw())
            self.data['frond'].use(4)
            assign(P,frond=4)
        if name=='bloom':
            if 'crystal' not in self.data:
                from . import crystals
                self.data['crystal']=raw_gl_tex(self.ctx,crystals.render())
            self.data['crystal'].use(4)
            assign(P,crystal=4)
        if name=='venation':
            from . import specimen
            if 'wings' not in self.data:
                self.data['wings']=raw_gl_tex(self.ctx,specimen.wings())
            self.data['wings'].use(4)
            assign(P,wings=4)
        assign(P,res=(self.w,self.h),frame=float(f),t=f/25.,u=float(u),travel=(f-start)/25.,scene=i,
               noiseMap=0,volume=1,plate=3)
        V.render(vertices=3)
        # The number plane is calculated from the optical image before grading.
        if self.reader is not None:
            a=self.buff.read(components=3,alignment=1)
            scan=np.frombuffer(a,np.uint8).reshape(self.h,self.w,3)
            self.reader.measure(f,scan).use(6)
        else:
            self.noise.use(6)
        self.off.build_mipmaps()
        self.screen.use()
        pg,v=self.postFX
        self.off.use(0)
        self.noise.use(2)
        assign(pg,meter=6,emulsion=emulsion,cameraFrame=float(exposure),res=(self.w,self.h),frame=float(f),u=float(u),scene=i,negative=0,noiseTex=2,
               softness=look[0],bloom=look[1],density=look[3],raster=look[2],dispersion=look[4])
        v.render(vertices=3)
        buf=self.screen.read(components=3,alignment=1)
        return np.frombuffer(buf,np.uint8).reshape(self.h,self.w,3)
