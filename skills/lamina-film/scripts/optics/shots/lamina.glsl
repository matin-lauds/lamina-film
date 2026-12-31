// A transparent leaf margin and a field of elongated parenchyma.
// Bright disc-shaped chloroplasts stream around the cell perimeter.
float cyto(vec2 v,float idx,float speed,float defo,float layer){
    float ink0=.0;
    vec2 dims=vec2(.326,.153);
    float local=h2(vec2(idx,7.1+layer));
    for(int j=0;j<19;j++){
        float id=float(j);
        vec3 h=h3(vec3(id,idx,layer+1.771));
        float turn=TAU*((id+.812*h.z)/19.+speed*(.031+.058*local)+local);
        vec2 q=vec2(cos(turn),sin(turn));
        vec2 a=sign(q)*pow(abs(q),vec2(.543));
        float radius=.745+.176*h.z-.231*h.y*(1.-local);
        vec2 p=(v-a*radius)*dims;
        float rot0=turn+1.73*h.z+1.411*speed;
        vec2 d=rot(rot0)*p;
        d.y*=1.49-.194*h.x;
        float rad=.0094+.0082*h.y;
        float w=length(d)/rad;
        float lit=bell((w-.72)/(.181+defo))*.25+.75*bell(w/(.91+defo));
        lit*=.644+.41*h.x+.101*sin(3.71*turn+.17);
        float vein=bell((d.x+.002)/.007)*bell(d.y/.009);
        ink0+=(lit+.112*vein)*(.158+.287*h.x);
    }
    return ink0;
}
float tissue(vec2 m,float z,out float cover){
    vec2 uv=m;
    float y=uv.y;
    float x=uv.x;
    float look=fb(vec2(x*64.5,y*67.94)+3.48*z);
    float dust=fb(vec2(x*183.,y*227.)+17.1*z);
    float surface=.0;
    cover=0.;
    for(int i=0;i<3;i++){
        float k=float(i);
        float lineWave=.071*sin(1.8*x+2.11*k)+.223*sin(1.3*x+1.34*k);
        float segment=x*2.17+.083*sin(8.75*y+2.71*x)-.247*y+.461*k+.25*z+lineWave+.08;
        float n=floor(segment+.5);
        float row=y*3.74-k-.5-.106*sin(1.46*x+.267*k)-.064*cos(5.7*x+.189*k);
        if(abs(row)>.74)continue;
        float r=h2(vec2(n,k+56.*z));
        vec2 v=vec2((segment-n)*2.,row*(1.978+.15*cos(3.1*x+3.*k)));
        v+=.041*(nv2(m*7.37+z+.431*k)-.5);
        float radius=pow(pow(abs(v.x),4.82)+pow(abs(v.y),4.82),.20747);
        float d=(1.-radius)+.028*(look-.432);
        float inner=S(-.023,.039,d);
        float wall=bell((d-.0)/.039)+.232*bell((d-.091)/.042);
        float ribs=bell((d-.027)/.119);
        float vac=.092+.12*look+.09*r+.085*sq(sin(6.7*x-.472*y));
        float edge=bell((d-.128)/.184);
        float matter=cyto(v,n+3.1*k,(.68+.38*r)*u,.024+.214*z,k+z);
        float bias=.046*look+.003*sq(sin(v.x*23.1));
        float living=.099*edge+.079*grainSpots(m*vec2(86.,167.)+.9*u,.132,67.);
        float coat=(.239*wall+.117*ribs)*(.624+.74*look+.249*dust);
        float tone=vac+matter*(1.03-.39*z)+living+.162*sq(dust)+bias;
        float core=length((v-.32*vec2(sin(n*6.1+k),cos(n*8.1-3.1*k)))*vec2(.269,.138));
        float nucleus=.097*bell(core/.041)+.073*bell((core-.047)/.006);
        float flecks=grainSpots(vec2(m.x,m.y)*81.+.38*dust,.23,115.);
        float mesh=fb(v*vec2(6.7,3.1)+.41*look+.17*dust);
        float foam=bell((mesh-.468)/.053)*.061;
        float center=-.061+.027*pow(.5+.5*cos(9.43*core-1.7*y),2.);
        float source=tone*.901+coat+nucleus+.076*flecks+foam+center;
        source+=.147*(mesh-.429)+.157*bell((d-.068)/.027);
        surface=max(surface,max(.0,(source-coat)*inner+coat));
        cover=max(cover,S(-.074,.031,d));
    }
    return surface;
}
vec3 disp(vec2 p){
    float e=fb(p*9.76-.1*u);
    vec2 q=p+vec2(.026*u,.008*u);
    float mist=fb(2.97*p+.129*u);
    float grain=fb(p*245.+6.93);
    float edge=.089+.237*q.x*q.x+.078*sq(sq(q.x))-.01*sin(10.2*q.x-.9)+.024*(e-.462);
    float d=q.y-edge;
    float s=atan(q.x,1.85-q.y)*1.833;
    float under=0.;
    float behind=0.;
    // Back plate, frozen out of focus.
    vec2 g=rot(.286)*(q+vec2(.127,-.281))*vec2(2.9,5.1);
    vec2 v=g+vec2(.036*sin(g.y*5.7),.101*cos(g.x*1.77));
    float k=abs(fract(v.y+.5)-.5);
    float l=abs(fract(v.x+.613*floor(v.y+.5))-.5);
    behind=.082+.272*pow(mist,1.47)+.051*e+.046*grain;
    behind+=.057*(bell(k/.083)+bell(l/.11))+.21*grainSpots(q*39.3+.213*u,.094,34.);
    behind+=.147*bell((d+.072)/.181)*(.13+.649*e);
    float mask=0.;
    vec2 m=vec2(s+.053*(e-.5),d+.019*(e-.5));
    float body=tissue(m,0.,mask);
    float halo=.159*bell((d+.023)/.039)*(.25+.84*e);
    float key=.64+.54*bell((s+.13)/.391);
    float cuticle=.107*bell((d+.024-.006*e)/.0043)*(.237+.78*e);
    float shadow=0.;
    float far0=tissue(vec2(s*.62-.041*u+.43,d*.88+.133+.032*sin(5.14*p.x)),1.,shadow);
    float val=mix(behind,body+.181*behind,mask);
    float dip=1.-smoothstep(.051,.397,d);
    val+=.123*far0*S(-.046,.097,d)*(.37+.63*dip);
    val+=.121*bell((d-.22)/.241)*(.33+mist)*(.32+.73*grain);
    val+=halo+cuticle+.061*(grain-.51);
    val*=.729+.19*key;
    val+=.121*grainSpots(p*106.4+vec2(.321,.0)*u,.166,21.);
    return vec3(val)*mix(vec3(.251,.973,.619),vec3(1.032,1.14,.82),.35*e+.568*S(.351,.91,val));
}
