"""Transport of an indicator through a thin moving layer.

The red product has a finite local development time. A dye concentration
and a reagent-arrival field move in the same incompressible flow.
"""
import cv2
import numpy as np
from .render import raw_gl_tex

def solve(H=900,W=1600):
    rng=np.random.default_rng(8937)
    def field(freq):
        a=rng.standard_normal((freq,round(freq*W/H)),dtype=np.float32)
        return cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
    j,i=np.indices((H,W),dtype=np.float32)
    x=(i-W/2)/H
    y=(j-H/2)/H
    # The front enters from the left and spreads up from a curved capillary.
    bank=.054+.26*x*x+.018*np.sin(5.*x-.35)
    r=y-bank
    lo=field(3)
    mid=field(7)
    coarse=field(15)
    D=np.minimum(.253+.331*x-.563*r+.173*(x+.63)**2,
                 .457+.254*x-.481*r+.132*np.abs(x+.483))
    D+=.032*lo+.026*mid+.007*coarse+.0023*field(31)
    D=np.maximum(D,-.08)
    # Bias the faster fissures on a smaller length scale. The fluid on
    # the other side of the meniscus has a different path to the reagent.
    D+=.128*np.minimum(1.,np.abs(r-.105)*4.9)
    weight=.5+.118*lo+.114*mid+.126*coarse+.079*field(29)+.038*field(70)
    pot=field(3)+.456*field(6)+.126*field(11)+.039*field(25)+.0076*field(47)
    pot2=field(10)+.41*field(16)+.124*field(31)
    for cx,cy,radius,strength in [(-.235,-.078,.202,2.95),(-.495,.072,.112,-1.02),
           (.106,-.049,.104,-.77),(.357,.125,.212,-2.02),(.007,.307,.13,1.42)]:
        pot+=strength*np.exp(-((x-cx)**2+(y-cy)**2)/(radius*radius))
    vy,vx=np.gradient(pot*H)
    by,bx=np.gradient(pot2*H)
    t=.181
    seed=np.clip((t-D)*12.8+.45,0,1)
    product=seed*seed*(3-2*seed)
    bundle=np.dstack((D,weight,product)).astype('float32')
    out=[]
    for k in range(55):
        if k%5==0:
            out.append(bundle.astype('float16'))
        # Backtrace and diffuse one substep. Velocity is orthogonal to the
        # gradient of the stream function. The asymmetric heads stretch.
        p=k/54
        tempo=float((.82+.21*np.sin(5.42*p))*.00064*H)
        swing=float(.141*np.sin(4.18*p-1.34))
        x0=i-tempo*(vy+swing*by)-.73
        y0=j+tempo*(vx+swing*bx)+.24
        flow=cv2.remap(bundle,x0,y0,interpolation=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        bundle=cv2.GaussianBlur(flow,(3,3),.474)
        t+=float(.0142*(.57+.791*np.sin(p*3.14159)**.69))
        q=np.clip((t-bundle[:,:,0])*(12.+1.2*bundle[:,:,1])+.5,0,1)
        rate=.412+.043*bundle[:,:,1]
        bundle[:,:,2]+=rate*np.maximum(0,q*q*(3-2*q)-bundle[:,:,2])
    return out

class Reaction:
    def __init__(self,ctx):
        self.ctx=ctx
        self.frames=[im.astype(np.float32) for im in solve()]
        self.tx=None
        self.idx=-1
    def get(self,f,u):
        # Interpolate material state before the nonlinear dye response. The
        # transport simulation can now be sampled at any output frame rate.
        k=max(0.,min(1.,float(u)))*(len(self.frames)-1)
        if self.idx!=k:
            if self.tx is not None:self.tx.release()
            i=min(int(k),len(self.frames)-2)
            w=k-i
            field=cv2.addWeighted(self.frames[i],1.-w,self.frames[i+1],w,0.)
            self.tx=raw_gl_tex(self.ctx,field)
            self.idx=k
        return self.tx
    def release(self):
        if self.tx is not None:self.tx.release()
