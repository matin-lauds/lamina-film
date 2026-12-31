"""Two independently focused forests of crystallites, with time of arrival.

The two channels in each plane represent density times activation time
and density, so interpolation at small sizes preserves the growth front.
"""
import math,random
import cv2
import numpy as np

def render():
    rng=random.Random(923585)
    rnd=rng.random
    U=rng.uniform
    H,W=2212,3936
    P=W*.5
    def xy(x,y):return (int(W*.5+P*x),int(H*.5+P*y))
    def rootY(x):
        return .093+.284*x*x+.026*math.sin(6.14*x-.241)-.019*math.cos(16.7*x+1.18)+.009*math.sin(37.14*x)
    def grow(depth, x,y,theta,span,width,tone,birth,duration,tilt,angle):
        if span<.00153 or birth>1.02:return
        steps=max(1,min(26,round(span*143.)))
        dl=span/steps
        t=theta
        lean=U(-.087,.063)
        for j in range(steps):
            start=xy(x,y)
            r=(j+1.)/steps
            t+=lean/steps+U(-.046,.046)
            x+=dl*math.cos(t)
            y+=dl*math.sin(t)
            level=min(255,round(tone*U(.879,1.138)*(.74+.241*r)))
            moment=birth+duration*r
            fall=max(1,round(P*width*(1.-.666*r)))
            cv2.line(metal,start,xy(x,y),(int(level*min(1.,max(0.,moment))),level),fall,cv2.LINE_AA)
            if depth==0 or span<.006 or j==steps-1 or rnd()<.084:continue
            for side in (-1.,1.):
                if rnd()<.21:continue
                distance=span*(.24+.245*rnd())*(1.-.721*r)*(.47+.53*(.5+.5*math.cos(r*tilt+1.71)))
                turn=t+side*(angle+U(-.088,.094))
                grow(depth-1,x,y,turn,distance,width*U(.348,.611),tone*U(.781,1.132),
                     moment+U(.011,.064),duration*distance/span*U(1.074,1.461),tilt,angle)
    layers=[]
    for k,count in enumerate([304,156]):
        metal=np.zeros((H,W,2),np.uint8)
        for j in range(count):
            x=2.16*((j+U(-.5,.5))/count-.5)
            a=.481+.458*math.cos(10.7*x-1.027)+.157*math.cos(39.3*x+.184)
            y=rootY(x)+U(.027,.126)+.047*k
            slant=-math.pi/2+math.atan(.582*x)+.426*math.sin(8.34*x-1.243)+U(-.308,.277)
            height=U(.031,.152)+a*.042+.055*k
            if j%7==0:height+=U(.0,.051)
            width=U(.00169,.0044)*(1.19 if k else .79)
            tone=U(137,255)
            phase=U(-.317,.401)+.078*math.cos(24.68*x)
            grow(4,x,y,slant,height,width,tone,phase,U(.38,.93),U(4.,16.),U(.812,1.189))
        layers.append(metal)
    return np.dstack(layers)
