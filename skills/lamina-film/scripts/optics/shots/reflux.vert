// Projected returning tracks from a tracer in the upper fluid.
// Each projected knot has a lifetime and different optical depth.
void main(){
    int h=gl_VertexID/num;
    int i=gl_VertexID%num;
    vec3 a=random3(h*3+55), b=random3(h*3+56), c=random3(h*3+57);
    vec3 n=random3(gl_VertexID+441114);
    vec3 r=random3(gl_VertexID+12231);
    float k=(float(i)+n.x)/float(num);
    float v=a.x, w=a.y;
    float ph=TAU*k;
    float s=k-.5;
    float time=u-.34;
    float center,span,tall,tilt,boost;
    float base=0.;
    float group=floor(float(h)/117.);
    vec3 band=random3(int(group)+53098);
    float bend=.063;
    if(h<1450){
        // Streamline bundles near the shear boundary.
        span=.19+.084*band.z+.041*(a.y-.5);
        tall=.166+.126*band.z+.04*(a.y-.5)+.039*band.y+.078*time;
        center=-.20+.031*band.x+.018*(c.x-.5)-.026*time;
        tilt=.086+.052*band.x+.033*(b.x-.5)+.06*time;
        bend=.024+.013*band.y;
        boost=.79;
    }else if(h<2560){
        span=.092+.109*band.z+.021*c.x;
        tall=.031+.164*band.z+.011*c.x+.02*sin(time*1.8);
        center=-.27+.033*band.y+.012*a.x+.002*time;
        tilt=.023+.047*a.x;
        bend=.029;
        boost=.984;
    }else{
        span=.041+.092*band.z+.028*a.x;
        tall=.021+.091*band.z+.009*(a.y-.5)+.011*sin(3.*time+2.*b.x);
        center=.312+.159*band.y+.014*a.x;
        tilt=-.03-.074*band.z;
        bend=.012;
        boost=.46;
    }
    float L=sin(PI*k);
    float X=-cos(PI*k)*span;
    float localPhase=4.71*band.x+.347*c.z;
    float roll=cos(ph*1.7+localPhase-1.52*time);
    X+=tilt*L+bend*sin(3.1*ph-.72+2.6*band.y+time*.64)*sq(L)*.33;
    float Z=tall*L*(.914-.16*roll)+.011*L*sin(3.6*ph+band.z*11.-1.61*time);
    float fly=(.0011+.004*a.z)*L;
    X+=fly*(sin(ph*6.-4.*time+5.*b.x)+.24*sin(ph*19.+b.y+5.17*time));
    Z+=fly*(.77*sin(ph*7.34+1.4*time+4.1*b.x)+.26*sin(ph*15.56+b.y-4.71*time));
    X+=.007*(r.x-.51)+.008*sin(ph+5.13*a.y)*L;
    Z+=.0061*(r.y-.48);
    float extent=.006+.091*b.x+.024*roll;
    float hot=bell((k-.143-.647*band.y-.067*time)/extent);
    float flicker=.47+.39*sin(4.32*ph+6.*band.y+3.61*v-3.77*time)+.147*sin(ph*18.+1.5*v-4.*time);
    float gray=.009+.032*sq(c.y)+.029*a.z;
    gray*=.127+.877*hot+sq(flicker)*.38;
    gray*=.39+1.28*n.z;
    float S0=center+X;
    float R=1.722;
    float dist=R+Z-.006;
    float az=S0/R;
    vec2 p=vec2(sin(az)*dist,.07+R-cos(az)*dist);
    p.y+=.022*sin(p.x*6.23+.18)+.017*cos(4.55*p.x-1.3);
    float bl=.427+5.41*pow(v,3.)+1.632*sq(w);
    float size=1.34+.84*b.z+.48*n.y;
    show(p,size,vec3(.98,.91,.84)*gray*1.736*boost,bl,.014);
}
