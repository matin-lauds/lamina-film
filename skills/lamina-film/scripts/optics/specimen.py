"""An imaginary odonate plate. Coordinates use the length of one wing.

Two outlines, a lattice of unequal polygons, a set of branching longitudinal
veins, and costa crossbars are built separately. The two membranes are seen
through a simulated polariser.
"""
import numpy as np, cv2
from scipy.interpolate import PchipInterpolator
from math import sin,cos,pi
W,H=4096,1664
def wing(rear,seed):
    rng=np.random.default_rng(seed)
    xs=[0,.045,.103,.245,.415,.535,.68,.77,.86,.928,.972,.993,1.]
    if rear:
        hi=[-.004,-.018,-.035,-.057,-.069,-.068,-.078,-.073,-.062,-.043,-.017,.003,.028]
        lo=[.021,.095,.173,.226,.215,.197,.168,.15,.138,.114,.084,.06,.028]
    else:
        hi=[-.004,-.017,-.025,-.038,-.048,-.052,-.061,-.058,-.048,-.036,-.018,.001,.022]
        lo=[.014,.031,.044,.089,.114,.125,.142,.151,.134,.106,.078,.051,.022]
    leading=PchipInterpolator(xs,hi)
    trailing=PchipInterpolator(xs,lo)
    span=.966
    def xy(x,y):
        return np.stack((W*(.017+span*x),W*(.123+span*y)),axis=-1)
    def points(s,v):
        return xy(s,leading(s)+(trailing(s)-leading(s))*v)
    def fill(img,c,val):
        cv2.fillPoly(img,[np.int32(np.rint(c))],int(val),lineType=cv2.LINE_AA)
    def ink(img,c,width,val=255,loop=False):
        cv2.polylines(img,[np.int32(np.rint(c))],loop,int(val),width,cv2.LINE_AA)
    def strip(x,v1,v2):
        return np.vstack((points(x,v1),points(x,v2)[::-1]))
    # face, ink, lens relief and pigmentation
    alpha=np.zeros((H,W),np.uint8)
    nets=alpha.copy()
    stain=alpha.copy()
    pane=alpha.copy()
    s=np.linspace(0,1.,1100)
    edge=strip(s,0,1)
    fill(alpha,edge,255)
    seeds=[]
    for row in range(25):
        yy=(row-6)*.0152
        for i in range(58):
            xx=(i+.5*(row%2)+rng.uniform(-.32,.32))*.0178
            y=yy+.005*sin(11*xx+row*.367)+.003*cos(31*xx-.48*row)+rng.uniform(-.004,.004)
            if xx<-.005 or xx>1.005:continue
            if y<leading(xx)-.027 or y>trailing(xx)+.027:continue
            x2,y2=xy(xx,y)
            if 1<x2<W-1 and 1<y2<H-1:seeds.append((float(x2),float(y2)))
    mesh=cv2.Subdiv2D((0,0,W,H))
    for site in seeds:mesh.insert(site)
    areas,centers=mesh.getVoronoiFacetList([])
    for j,facet in enumerate(areas):
        if len(facet)<3:continue
        fill(pane,facet,rng.integers(55,216))
        ink(nets,facet,rng.choice([2,2,3,4]).item(),rng.integers(154,194),True)
    mask=np.zeros_like(nets)
    fill(mask,strip(s,0,.21),255)
    nets[mask>120]=0
    for j,(y0,y1,count) in enumerate([(0,.079,49),(.079,.211,44)]):
        for k in range(1,count):
            u0=(k+rng.uniform(-.21,.18))/count
            q=np.linspace(0,1,10)
            x=np.clip(u0+.009*(q-.5)*rng.uniform(-.39,1.14)+.00086*np.sin(pi*q),.0,1.)
            ink(nets,points(x,y0+q*(y1-y0)),3 if j else 4,211)
    # Branches leave a main rachis, terminate at another vein or disappear
    # into the edge. Quadrilateral cells taper at the base.
    ribs=[
      (0.,1.,[.0,.0,.0,.0,.0],9),(0.,.998,[.079,.079,.079,.079,.079],6),
      (.0,1.,[.217,.213,.208,.214,.21],6),
      (.0,1.,[.297,.335,.289,.321,.504],8),
      (.06,.984,[.298,.394,.411,.576,.99],6),
      (.0,.911,[.418,.453,.498,.72,.998],7),
      (.14,.714,[.462,.538,.661,.745,1.],5),
      (.0,.56,[.578,.629,.683,.801,1.],8),
      (.0,.368,[.659,.762,.881,.972,1.],5),
      (.51,.811,[.608,.659,.707,.809,1.],5),
      (.63,.947,[.31,.417,.452,.596,.786],5)]
    if rear:
        ribs.extend([(.0,.259,[.613,.771,.808,.964,1.],6),
                     (.06,.305,[.679,.658,.732,.82,.985],4)])
    for a,b,v,w in ribs:
        u=np.linspace(a,b,377)
        q=PchipInterpolator(np.linspace(a,b,len(v)),v)(u)
        if min(v)>.25:q+=.005*sin(942.*a+2.13)*np.sin(62*u)
        trace=points(u,q)
        ink(nets,trace,w,246)
        ink(nets,trace[:116],w+2,248)
    ink(nets,edge,10,252,True)
    # Wing nodus, discoidal triangle and the tapered pterostigma.
    ink(nets,points(np.array([.466,.492,.511]),np.array([.0,.212,.29])),8)
    ink(nets,points(np.array([.092,.222,.288,.092]),np.array([.31,.625,.456,.31])),8)
    u=np.linspace(.781 if not rear else .776,.844 if not rear else .853,76)
    patch=np.vstack((points(u,.011),points(u+.023,.096)[::-1]))
    fill(stain,patch,244)
    ink(nets,patch,7,240,True)
    # Each window is slightly bowed away from its stiff rim.
    dist=cv2.distanceTransform((nets<90).astype('uint8'),cv2.DIST_L2,5)
    relief=np.uint8(np.clip((np.minimum(dist,35.)*4.7+pane*.44),0,255))
    shade=106.*np.exp(-np.linspace(0,7,W))+49.*np.exp(-((np.linspace(0,1,W)-.823)/.084)**2)
    stain=np.uint8(np.minimum(255,stain+shade[None,:]))
    for img in [nets,relief,stain]:
        img[alpha==0]=0
    return cv2.merge((alpha,nets,relief,stain))

def wings():
    return np.concatenate((wing(False,7561),wing(True,1516)),axis=0)
