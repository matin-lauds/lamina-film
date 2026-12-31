// Cross-sections through a folded petal at several focal depths.
// The two outputs are the density of the mesophyll and the structural
// channels resolved by the instrument. Both cameras use the same slice.
struct Petal { float s; float d; float edge; float signal; float vein; float scatter; float cells; float fil; float pigment; };
Petal sectionAt(vec2 p,float z) {
    vec2 a=p+vec2(-.016*z,.008*z);
    float fog=fb3(vec3(a*5.37+7.13,.429*z));
    float mid=fb3(vec3(a*26.3+.631*fog,9.417+.521*z));
    float grain=fb(289.*a);
    float x=a.x-.017;
    float edge=.056+.274*x*x+.041*sq(sq(x))+.023*sin(5.73*x+.42)
        +.013*sin(9.61*x-.741)-.011*cos(18.71*x+2.887)+.057*(fog-.51)+.015*(mid-.451);
    float d=a.y-edge;
    float s=atan(x,1.782-a.y)*1.766;
    float t=s+.418*d+.046*sin(3.1*s-9.*d+z)-.091*z;
    float y=d+.031*cos(6.7*s+z)+.021*sin(11.4*s+6.4*d);
    vec2 q=vec2(t,y)+.0139*(nv2(17.7*a+.481*mid)-.451);
    q+=.108*(nv2(3.1*a+3.36+.19*z+.217*fog)-.491);
    vec2 warp=q+vec2(.051*cos(q.y*12.3-.237),.09*sin(4.14*q.x+1.3)+.0092*cos(q.x*18.214+.9));
    float core=fb3(vec3((warp+vec2(0.,.1*z))*vec2(4.8,8.4),3.14+z*.686));
    float wool=fb3(vec3(warp*vec2(29.,9.)+.676*core,24.117+z*.853));
    float spot=fb3(vec3(q*vec2(9.3,10.5)+.4*fog,8.416+z*.468));
    float fib=fb3(vec3(warp*vec2(67.,21.)+.761*core+.498*mid,13.12+z));
    float thickness=.024+.076*fog+.027*mid;
    float l=y-.042-.034*cos(5.1*t+.41)-.067*sq(t+.16);
    float groove=bell(l/(.013+.041*mid));
    float coil=y-.25+.105*cos(s*5.6-.68+.17*z)+.039*(fog-.48);
    float groove2=bell((coil-.008)/(.034+.034*fog));
    float strand=bell((warp.x-.328*sin(4.7*warp.y-.073)+.128)/.096);
    float relief=sin(10.641*warp.x+2.144*warp.y+.37*wool-.51*z);
    float rank=.36*groove+.32*groove2+.17*strand+.068*relief+.13*mid;
    float signal=.696*core+.33*wool+.184*mid+.12*fib-.343;
    signal+=.472*rank+.372*spot-.217;
    float cavity=bell((l-.106-.033*core)/.079)*S(.151,.768,spot+.084*relief);
    float opening=bell((coil-.091)/.089)*S(.24,.657,1.-core+.21*relief);
    signal-=.421*cavity+.48*opening;
    float vein=.42*groove+.49*groove2+.12*relief+.21*wool+.14*strand;
    float fil=fb(vec2(48.1*warp.x,123.25*warp.y)+1.11*spot+.36*mid+.014*z);
    float pigment=.64*mid+.27*fog+.16*grain;
    return Petal(s,d,edge,signal,vein,.5*spot+.5*wool,core,fil,pigment);
}
