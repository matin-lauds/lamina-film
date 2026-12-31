"""Additional exposures for the microscope, all drawn or simulated at runtime."""
import moderngl as gl
from .render import SHADERS, assign

class Exposure:
    def __init__(self, name, ctx, w, h, count, segments=1):
        self.ctx,self.w,self.h,self.count,self.seg=ctx,w,h,count,segments
        self.tx=ctx.texture((w,h),4,dtype='f2')
        self.tx.repeat_x=self.tx.repeat_y=False
        self.fbo=ctx.framebuffer([self.tx])
        src=(SHADERS/'points.vert').read_text('utf8')+'\n#line 1\n'+(SHADERS/(name+'.vert')).read_text('utf8')
        self.prog=ctx.program(vertex_shader=src,fragment_shader=(SHADERS/'points.frag').read_text('utf8'))
        self.vao=ctx.vertex_array(self.prog,[])
    def get(self,f,u):
        ctx=self.ctx
        self.fbo.use()
        ctx.viewport=(0,0,self.w,self.h)
        self.fbo.clear()
        ctx.enable_only(gl.BLEND|gl.PROGRAM_POINT_SIZE)
        ctx.blend_func=(gl.ONE,gl.ONE)
        assign(self.prog,frame=float(f),u=float(u),resolution=(self.w,self.h),N=self.count,num=self.seg)
        self.vao.render(mode=gl.POINTS,vertices=self.count*self.seg)
        ctx.disable(gl.BLEND|gl.PROGRAM_POINT_SIZE)
        self.tx.build_mipmaps()
        return self.tx

    def release(self):
        for item in [self.vao,self.prog,self.fbo,self.tx]:item.release()


def prepare(name,ctx,w,h):
    if name=='reaction':
        from .chemistry import Reaction
        return Reaction(ctx)
    if name=='vernier':
        from .meter import Plate
        return Plate(name,ctx)
    if name=='chamber':return Exposure(name,ctx,w,h,410,3800)
    settings={'current':(102000,14),'reflux':(3300,669),'pappus':(21800,175)}
    if name in settings:return Exposure(name,ctx,w,h,*settings[name])
    return None
