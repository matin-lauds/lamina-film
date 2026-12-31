"""Tapered, curving veins within the upper half of a single cotyledon.
Lines are rasterised once at a scale independent of the output size.
"""
import numpy as np
import cv2
from math import pi, sin, cos, sqrt
from random import Random

def draw():
    w,h=4608,1728
    mid=np.zeros((h,w),np.uint8)
    ridge=mid.copy()
    small=mid.copy()
    rng=Random(879123)
    def strand(start,bend,tip,radius,depth):
        a=np.asarray(start); b=np.asarray(bend); c=np.asarray(tip)
        t=np.linspace(0.,1.,137)
        v=t[:,None]
        pts=a*(1-v)**2+2*b*(1-v)*v+c*v*v
        vel=2*(b-a)[None,:]*(1-v)+2*(c-b)[None,:]*v
        normal=vel[:,::-1]*[-1,1]
        normal/=np.linalg.norm(normal,axis=1,keepdims=True)+.0001
        wobble=(.0042 if depth==0 else .0021)*np.sin(t*pi*1.3+rng.random()*pi)
        pts+=normal*wobble[:,None]*np.sin(pi*v)
        taper=.091+.909*(1.-t)**1.18
        def band(canvas,s,offset,lum):
            width=(taper*radius*s)[:,None]
            shape=np.vstack([pts+normal*width*(offset+1.),(pts+normal*width*(offset-1.))[::-1]])
            p=shape*2304+[w*.5,96]
            cv2.fillPoly(canvas,[np.int32(p*16)],lum,cv2.LINE_AA,shift=4)
        plane=mid if depth==0 else small
        band(plane,1.,0.,221 if depth==0 else (204 if depth==1 else 138))
        band(ridge,.29,-1.4,243 if depth<1 else 161)
        if depth>1:return
        for t0 in rng.sample(range(24,114,9),6 if depth==0 else 3):
            x,y=pts[t0]
            if y<.042:continue
            side=1 if (t0%2)==0 else -1
            r=rng.uniform(.205,.373) if depth==0 else rng.uniform(.039,.103)
            angle=np.arctan2(vel[t0,1],vel[t0,0])+side*rng.uniform(.533,1.122)
            tip=(x+r*cos(angle),max(.016,y+r*sin(angle)*.69-.022))
            bend=(x+.665*r*cos(angle-.39*side),max(.014,y+.59*r*sin(angle-.39*side)))
            strand((x,y),bend,tip,max(.0014,taper[t0]*radius*.39),depth+1)
    for a,b,c,radius in [
        ((.212,.755),(.041,.36),(-.453,.031),.034),
        ((.028,.46),(-.15,.34),(-.876,.087),.018),
        ((.405,.751),(.215,.351),(.206,.022),.022),
        ((.297,.496),(.468,.171),(.756,.052),.021),
        ((-.331,.70),(-.531,.357),(-1.01,.15),.019),
        ((.702,.627),(.784,.426),(1.057,.173),.016)]:
        strand(a,b,c,radius,0)
    # Minor veins enclose areoles of different sizes and contain short
    # blind termini. The deformed network and the main veins share a plane.
    mesh=cv2.Subdiv2D((0,0,w,h))
    rng=Random(4467)
    for j in range(18):
        for k in range(36):
            p=(k+rng.uniform(.14,.86))*w/36
            q=(j+rng.uniform(.13,.87))*h/18
            mesh.insert((p,q))
    cells,centres=mesh.getVoronoiFacetList([])
    filaments=np.zeros_like(small)
    for cell,(x,y) in zip(cells,centres):
        if np.max(np.abs(cell))>4*w:continue
        cv2.polylines(filaments,[np.int32(np.rint(cell))],True,rng.randint(62,183),rng.choice([2,3,4]),cv2.LINE_AA)
        if rng.random()<.64:
            i=rng.choice(range(len(cell)))
            a=cell[i]*.463+cell[i-1]*.537
            target=np.array([x,y])*.75+.25*cell[(i+1)%len(cell)]
            b=a*.51+target*.49+np.array([rng.uniform(-8,8),rng.uniform(-8,8)])
            cv2.polylines(filaments,[np.int32([a,b,target])],False,rng.randint(42,193),2,cv2.LINE_AA)
    return np.dstack([mid,ridge,small,filaments])
