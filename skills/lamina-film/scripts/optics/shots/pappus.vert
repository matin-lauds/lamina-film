// The lower half of the plate is inside a seed head. Each umbrella is a
// bundle of independent rays with a common axis and its own plane of focus.
void main(){
    int strand=gl_VertexID/num, j=gl_VertexID%num;
    const int band=100;
    int id=strand/band, ray=strand%band;
    vec3 a=random3(501+id*3),b=random3(502+id*3),c=random3(503+id*3);
    vec3 z=random3(37003+strand*2),zz=random3(37004+strand*2);
    float x=(float(j)+z.y*.45)/float(num);
    vec3 m=random3(753779+gl_VertexID);
    float angle=(float(ray)+z.x*.89)*TAU/93.;
    float s=2.37*(fract(.61803399*float(id)+.451)-.5);
    float layer=float(id%13)/12.;
    float R=1.726;
    float d=.089+.39*pow(layer,1.59)+.079*(a.x-.5);
    float theta=s/R;
    float sw=.082*sin(u*1.547+6.9*s+2.7*b.y)+.58*(b.z-.5);
    float phi=theta+sw;
    float wide=.074+.069*b.y;
    float plane=.24+.486*b.x;
    float arm=.133+.127*a.z;
    float length0=.69+.356*z.z;
    float h=.024+.051*a.y;
    float shade=.31+.676*c.z;
    float defocus=.682+12.1*pow(abs(c.y-.36)*1.58,2.)+3.41*sq(layer);
    vec2 origin=vec2((R-d)*sin(theta),.045+R-(R-d)*cos(theta));
    origin+=vec2(.021*u+.035*(a.z-.5)*u, .005*sin(3.34*u+a.y*8.8));
    origin+=arm*vec2(sin(phi)-sin(theta),-cos(phi)+cos(theta))*.91;
    if(id>=174){
        s=(float(id-174)-21.5+.69*b.x)*.051;
        theta=s/R;
        d=.071+.051*(c.x-.56)+.012*sin(s*12.91);
        phi=theta+.11*sin(s*12.+1.47*u)+.39*(b.y-.5);
        origin=vec2((R-d)*sin(theta),.045+R-(R-d)*cos(theta));
        origin+=vec2(.017*u+.004*cos(3.31*u+s),.002*sin(2.3*u+a.y));
        h=.047+.029*a.y;
        wide=.079+.054*b.z;
        shade=.64+.34*c.y;
        defocus=1.12+2.101*c.z;
    }
    if(id==19 || id==84 || id==24){
        float k=id==19?0.:id==84?1.:id==24?2.:3.;
        origin=k==0.?vec2(-.336,-.17):k==1.?vec2(.264,-.091):k==2.?vec2(.723,-.304):vec2(-.798,-.063);
        phi=(-.289+.886*k)+.29*u;
        origin+=u*vec2(.102+.017*k,-.041-.037*a.x);
        wide=k==0.?.153:k==1.?.113:.083;
        h=wide*.381;
        arm=wide*1.32;
        plane=.313;
        defocus=k==0.?.41:k==1.?2.9:6.02;
        shade=k==0.?1.39:k==1.?1.23:.62;
    }
    vec2 q;
    float intensity,thickness;
    if(ray<93){
        float bend=.046*sin(4.7*x+8.1*zz.z)+.047*sq(x)*sin(2.24*u+3.1*s);
        float r=wide*length0*pow(x,1.11);
        q=vec2(cos(angle+bend)*r,-h*length0*x*(1.394-.394*x)+sin(angle)*plane*r);
        q.x+=.018*x*x*sin(2.1*u+6.91*s);
        q.y+=(.00122*sin(14.2*x+9.8*z.z)+.00211*(zz.y-.5))*x;
        q+=.00094*(m.xy-.5)*x;
        intensity=(.09+.695*sq(zz.y))*(.42+1.61*m.z)*(.33+.744*x);
        intensity*=.79+.497*sq(cos(angle+1.2*u+4.*s));
        intensity*=.92+.44*bell((x-.911)/.073)+.31*bell((x-.187)/.10);
        thickness=1.01+.51*zz.z+1.36*pow(m.y,7.);
        defocus+=1.88*sq(sin(angle))*x;
    }else{
        float knot=bell((x-.879)/.094);
        q=vec2(.012*x*x*sin(6.71*a.z+1.33*u),arm*x);
        q.x+=(float(ray-96))*(.00041+.00177*knot);
        intensity=(.167+.187*z.x)*(1.-.49*x+1.21*knot)*(.4+.6*m.y);
        thickness=2.16;
        defocus+=3.4*x;
    }
    vec2 p=origin+rot(-phi)*q;
    float key=bell((p.x+.19+.48*p.y)/.507);
    float light=(.64+.51*key)*shade;
    float micro=bell((p.x-.178+.2*sin(5.*angle))/.098);
    vec3 material=mix(vec3(.417,.557,.556),vec3(.952,.881,.694),.29+.707*key);
    material+=.38*micro*vec3(.609,.627,.515);
    show(p,thickness,material*.891*intensity*light,defocus,.72);
}
