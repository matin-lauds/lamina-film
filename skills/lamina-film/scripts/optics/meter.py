"""Instrument reticles. Positions are measured in frame heights from the centre."""
import cv2, numpy as np, math
from scipy.spatial import Delaunay
from .render import raw_gl_tex
H=1728
W=H*16//9

def xy(x,y):
    return (round(H*x+.5*W),round(H*y+.5*H))

class Plate:
    def __init__(self,name,ctx):
        self.ctx=ctx
        self.name=name
        self.tex=None
        self.last=None
    def stroke(self,i,a,b,w,v=255):
        cv2.line(self.paper[i],xy(*a),xy(*b),int(v),max(1,round(w*H)),cv2.LINE_AA)
    def poly(self,i,pts,w,v=255,closed=False):
        cv2.polylines(self.paper[i],[np.int32([xy(*p) for p in pts])],closed,int(v),max(1,round(H*w)),cv2.LINE_AA)
    def dash(self,i,a,b,w,seg=.056,v=242,phase=0):
        a=np.array(a)
        d=np.array(b)-a
        l=np.linalg.norm(d)
        t=d/l
        for r in np.arange(phase*seg,l,seg):
            self.stroke(i,a+r*t,a+min(l,r+.49*seg)*t,w,v)
    def circle(self,i,x,y,rad,w,v=255):
        cv2.circle(self.paper[i],xy(x,y),round(rad*H),int(v),max(1,round(w*H)) if w else -1,cv2.LINE_AA)
    def print(self,i,x,y,text,h=.031,width=.0023,align='left',v=226,style=0,track=0.):
        font=[cv2.FONT_HERSHEY_SIMPLEX,cv2.FONT_HERSHEY_DUPLEX,cv2.FONT_HERSHEY_PLAIN,cv2.FONT_HERSHEY_COMPLEX][style]
        thickness=max(1,round(width*H))
        scale=h*H/cv2.getTextSize('A',font,1,thickness)[0][1]
        adv=[cv2.getTextSize(ch,font,scale,thickness)[0][0]+H*track for ch in text]
        x,y=xy(x,y)
        x-=sum(adv)*{'left':0,'center':.5,'right':1}[align]
        for ch,d in zip(text,adv):
            cv2.putText(self.paper[i],ch,(round(x),y),font,scale,int(v),thickness,cv2.LINE_AA)
            x+=d
    def vernier(self):
        # Numbers are printed on moving chart paper, along the radius.
        for k,val in [(-2,'8'),(-1,'9'),(0,'10'),(1,'11'),(2,'12')]:
            angle=k*.201
            x=math.sin(angle)*1.535
            y=1.633-math.cos(angle)*1.535
            self.print(0,0,.018,val,.049,.00335,'center',238,3,-.0017)
            cx,cy=xy(.0,.0)
            m=cv2.getRotationMatrix2D((cx,cy),-math.degrees(angle),1.)
            m[0,-1]+=x*H
            m[1,-1]+=y*H
            dst=cv2.warpAffine(self.paper[0],m,(W,H),flags=cv2.INTER_CUBIC)
            self.paper[0].fill(0)
            np.maximum(self.paper[1],dst,out=self.paper[1])

    def get(self,f,u):
        if self.tex is not None: return self.tex
        self.paper=np.zeros((4,H,W),np.uint8)
        self.vernier()
        self.tex=raw_gl_tex(self.ctx,np.moveaxis(self.paper,0,-1))
        self.paper=None
        return self.tex
    def release(self):
        if self.tex is not None:self.tex.release()
        self.tex=None

    def measure(self,frame,scan):
        f=int(frame)
        if self.last==f:return self.tex
        self.release()
        self.last=f
        self.paper=np.zeros((4,H,W),np.uint8)
        getattr(self,self.name)(f,scan)
        self.tex=raw_gl_tex(self.ctx,np.moveaxis(self.paper,0,-1))
        self.paper=None
        return self.tex

    def track(self,f,scan):
        # Two independent search windows. A matched blob is the local maximum
        # of a difference-of-Gaussians filter in the newly exposed section.
        j=f-92
        h,w=scan.shape[:2]
        gray=cv2.cvtColor(scan,cv2.COLOR_RGB2GRAY)
        # Frame extends over a wider sensor. The visible field is only the
        # central crop. Outside neighbours are still vertices in the triangulation.
        landing=[(-.53,.437),(-.381,.226),(-.321,.43),(.286,.086),
                 (.605,.294),(.115,.368),(-.466,.399),(.469,.214),
                 (.678,.404),(-.023,.19),(-.695,.309),(-.117,.466),
                 (.385,.471),(.648,.239),(-.612,.46),(.197,.121)]
        order=[(0,-1),(0,3),(0,3), (1,7,11), (14,4),(-3,12),(2,12),(2,13),
               (2,-2),(6,5,8),(6,8),(0,15),(0,15), (10,-2), (10,7)]
        free={-1:(.749,-.56),-2:(1.24,.105),-3:(-1.122,.643)}
        def feature(which):
            if which in free:return np.array(free[which]),0.,0.
            x,y=landing[which]
            x+=.015*math.sin(.24*j+which)
            col=int(w*.5+h*x);row=int(h*(y+.5));r=round(.103*h)
            x0=max(0,col-r);y0=max(0,row-r)
            crop=gray[y0:row+r,x0:col+r].astype('float32')
            a=cv2.GaussianBlur(crop,(0,0),.0057*h)
            b=cv2.GaussianBlur(crop,(0,0),.016*h)
            yy,xx=np.ogrid[:a.shape[0],:a.shape[1]]
            window=np.exp(-((xx+x0-col)**2+(yy+y0-row)**2)/(.071*h)**2)
            respond=(a-b+.023*a)*window
            iy,ix=np.unravel_index(respond.argmax(),a.shape)
            support=np.maximum(.0,respond-.39*respond[iy,ix])
            mask=support*np.exp(-((xx-ix)**2+(yy-iy)**2)/(.021*h)**2)
            m=cv2.moments(mask.astype('float32'))
            if m['m00']>.01:
                ix,iy=m['m10']/m['m00'],m['m01']/m['m00']
            return np.array([(x0+ix-w*.5)/h,(y0+iy)/h-.5]),float(a[round(iy),round(ix)])/255.,float(respond.max())/255.
        pts=[feature(i) for i in order[j]]
        # Delaunay neighbours on the extended strip. Small feature groups
        # enter/leave the field independently of the upper envelope.
        st=[0,1,1,2,3,3,4,4,5,6,6,7,7,8,9][j]
        rng=np.random.default_rng(325+st)
        phantom=[[-1.02,rng.uniform(.067,.337)],[1.064,rng.uniform(-.24,.228)]]
        for i in range(5):
            phantom.append([-.95+.453*i+rng.uniform(-.16,.18),rng.uniform(.591,.881)])
        phantom.extend([[-1.61,.82],[1.41,.83]])
        if j in (0,2,11,12):phantom.append([.558,-.68])
        xy0=np.vstack([[p[0] for p in pts],phantom])
        edges=set()
        for i0,i1,i2 in Delaunay(xy0).simplices:
            for a,b in ((i0,i1),(i1,i2),(i2,i0)):
                edges.add(tuple(sorted((int(a),int(b)))))
        for i,(a,b) in enumerate(sorted(edges)):
            if a>=len(pts):continue
            A,B=xy0[a],xy0[b]
            v=B-A
            d=np.linalg.norm(v)
            if d>1.39:continue
            if j in (4,5,8,10,13) and b>=len(pts) and d>.656:continue
            if j in (6,7) and b>=len(pts) and i%2:continue
            if b>=len(pts) and v[1]>.34 and abs(v[0])<.094:continue
            t=v/d
            self.dash(1,A+.012*t,B-.017*t,.00335,.098,243,.09+.13*(i%3))
        for i,(pt,strength,resp) in enumerate(pts):
            if strength<=0.:continue
            x,y=pt
            ra=.042+min(.08,resp*.34)+.034*(.5+.5*math.sin(st*2.+i*3.1))
            rb=.036+min(.047,strength*.055)
            rect=[(x-ra,y-rb),(x+ra,y-rb),(x+ra,y+rb),(x-ra,y+rb)]
            for j0,(x0,y0) in enumerate(rect):
                gx=(x-x0)*.513
                gy=(y-y0)*.513
                v=[(x0+gx,y0),(x0,y0),(x0,y0+gy)]
                self.poly(3,v,.0082,248)
                self.poly(0,v,.0043,237)
            self.circle(3,x,y,.036,.0015,113)
            # Optical register. The dark halo prevents white-on-white erasure.
            for sg in (-1.,1.):
                delta=np.array([.029,.0]) if sg<0 else np.array([.0,.029])
                self.stroke(3,pt-delta,pt+delta,.0057,75)
                self.stroke(2,pt-delta,pt+delta,.0037+(.0016 if not i else .0))
            # Sub-pixel horizontal coordinate obtained from the image moment.
            loc=(x*1080.+960.)
            label='%.7f'%loc
            TextX=max(-.863,min(.557,x-ra-.015))
            TextY=y-rb-.033
            self.print(3,TextX+.0015,TextY+.003,label,.029,.0024,v=73,style=0,track=-.0006)
            self.print(1,TextX,TextY,label,.029,.00113,v=226,style=0,track=-.0006)



    def microns(self,i,x,y,size=.036,th=.0028):
        a=size
        self.poly(i,[(x,y+.28*a),(x+.061*a,y-.699*a),(x+.05*a,y-.169*a),
                  (x+.191*a,y),(x+.364*a,y),(x+.519*a,y-.161*a),(x+.545*a,y-.669*a),
                  (x+.544*a,y-.09*a),(x+.617*a,y)],th)
        self.print(i,x+.714*a,y,'m',size,th,v=245)
    def echo(self,f,scan):
        # Depth is measured along an oblique beam. The operator first
        # gates a fan, then samples the two strongest separated returns.
        j=sum(f>=n for n in (249,252,255))
        h,w=scan.shape[:2]
        gray=cv2.cvtColor(scan,cv2.COLOR_RGB2GRAY)
        theta=[.301,.259,.194,.153][j]
        def polar(ang,d):
            return np.array([-.089+(1.645-d)*math.sin(ang),1.692-(1.645-d)*math.cos(ang)])
        def rule(theta0,theta1,depth,width,ch,value):
            self.poly(ch,[polar(a,depth) for a in np.linspace(theta0,theta1,164)],width,value)
        def read(beam):
            y=np.linspace(.019,.378,396)
            dx=np.linspace(-.023,.023,25)
            X=-.089+np.sin(beam+dx[None,:])*(1.645-y[:,None])
            Y=1.692-np.cos(beam+dx[None,:])*(1.645-y[:,None])
            patch=cv2.remap(gray,np.float32(w/2+X*h),np.float32(h/2+Y*h),cv2.INTER_LINEAR)
            raw=patch.astype(np.float32).mean(axis=1)
            val=cv2.GaussianBlur(raw[None,:],(0,0),4.11)[0]
            j0=int(np.argmax(val[:205]))
            j1=236+int(np.argmax(val[236:370]))
            return (y[j0],y[j1],val[j0],val[j1])
        near,far,hot,cold=read(theta)
        # The shallow index has fine inward and outward graduations. It
        # sits on the surface. Only the active wedge has full brightness.
        a0=theta-.059
        a1=theta+.059
        for k in range(-34,43):
            a=k*.0156
            big=k%10==0
            length=.042 if big else .025 if k%5==0 else .011
            self.stroke(2,polar(a,-.004),polar(a,-length),.0045 if big else .00216,208 if big else 164)
        rule(-.564,.697,-.006,.0024,2,188)
        rule(a0,a1,-.011,.0113,0,248)
        for beam in (a0,a1):
            self.stroke(0,polar(beam,-.021),polar(beam,.485),.0027,225)
        pos=polar(theta,-.021)
        self.poly(0,[polar(theta-.016,-.053),pos,polar(theta+.016,-.053)],.0042,250,True)
        # The small distance scale uses the slant range of the active ray.
        for i in range(1,12):
            d=i*.035
            self.stroke(1,polar(a0,d),polar(a0-.006-.006*(i%3==0),d),.0033,228)
        for r in [near,far]:
            target=polar(theta,r)
            for angle in [0.,math.pi*.5]:
                ds=np.array([math.cos(angle-theta),math.sin(angle-theta)])
                self.stroke(3,target-.026*ds,target+.026*ds,.0097,219)
                self.stroke(1,target-.026*ds,target+.026*ds,.00396,247)
        self.dash(1,polar(theta,near+.036),polar(theta,far-.036),.0028,.022,211)
        # Printed range value and a secondary, fainter channel identifier.
        label=polar(theta,-.091)
        self.print(1,label[0]-.015,label[1],'%.1f'%((far-near)*100),.043,.0029,'right',244,0,-.0016)
        self.microns(0,label[0]+.003,label[1],.034,.00271)
        # A segmented reference wedge occupies the far left of the plate.
        sx=-.731
        for k in range(7):
            y=-.046+k*.021
            self.stroke(1,(sx,y),(sx+.034,y),.0104,247-34*k)
        self.print(1,sx+.048,-.034,str(int(round(hot))),.022,.00173,'left',208,2)
        self.print(1,sx+.048,.087,'0',.022,.00173,'left',208,2)
