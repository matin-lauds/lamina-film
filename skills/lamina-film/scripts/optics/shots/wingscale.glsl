// Overlapping scales at a butterfly wing margin. A single articulated fan
// of ribs belongs to each scale. Motion is rotation about the hidden base.
#include "press.inc"
vec3 disp(vec2 p){
    float phase=u-.5;
    float s=atan(p.x-.027,1.814-p.y)*1.78;
    float y=p.y-.081-.283*sq(p.x)-.026*sq(sq(p.x))+.012*sin(s*6.41+.2)-.008*cos(s*11.21);
    float grain=fb(p*257.);
    float tissue=fb(p*27.31+.118*u);
    float tone=fb(4.32*p-.123*u);
    float ground=.056+.167*tone+.091*tissue+.043*grain;
    float behind=sin(11.71*s+5.8*y+.31*phase);
    float old=.168*bell((y+.011*behind+.127+.28*s)/.187);
    float nearstrip=fb(vec2(4.9*y,24.6*s-14.28*y));
    float image=ground+old*(.27+.69*nearstrip);
    float farRibs=fb(vec2(61.*s-24.*y,6.1*y)+.13*phase);
    image*=.76+.41*farRibs;
    vec3 result0=image*vec3(.536,.691,.652);
    vec3 background=result0;
    float occlusion=0.;
    for(int j=0;j<3;j++){
        float k=float(j);
        float pitch=.238-.014*k;
        float offset=sin(3.21*k+1.6)*.094-.011*phase;
        float z0=floor((s+offset+.194*y)/pitch+.5);
        for(int i=-1;i<=1;i++){
            float idx=z0+float(i);
            vec3 seed=h3(vec3(idx,k,38.36));
            float x0=idx*pitch-offset;
            float tilt=-.237+.121*seed.y+.291*sin(3.11*x0-1.37)+(.044+.023*seed.x)*phase;
            float swing=.018*sin(7.4*x0+1.6*k+1.13*u);
            float base=.291+.043*sin(4.2*x0+.21*k)+k*.241+.023*seed.z;
            vec2 q=rot(tilt)*(vec2(s-x0+.016*k*phase,y-base)+vec2(swing,.017*phase*seed.z));
            q.x+=.104*sq(q.y);
            float width=.147+.05*seed.x-.036*q.y-.28*sq(q.y);
            float x=q.x/max(.063,width);
            float r=abs(x);
            if(r>1.38)continue;
            float bend=.336-.063*seed.y+.024*sin(4.1*x0+.948);
            float sca=.013*cos((9.14+5.34*seed.x)*x+2.27*seed.z)+.004*cos(21.34*x);
            sca+=.007*(fb(vec2(x*18.45,8.7*seed.z))-.51);
            sca+=.0037*pow(.5+.5*sin(61.3*x+3.4*seed.x),4.);
            float lip=q.y+bend-.041*pow(r,3.39)-sca-.013*(tissue-.51);
            float margin=(1.-r)*width;
            float d=softMin(lip,margin,.053)+.0012*(grain-.511);
            float cover0=S(-.0016,.0017,d);
            float v=q.y+.021*sin(4.76*q.x-.41)*x;
            float creases=fb(vec2(8.933*x,v*8.83)+seed.xy);
            float warp=.39*(creases-.51)+.086*(grain-.51)+.225*sin(3.63*x+2.45*seed.z);
            float lon=x*(12.21+3.82*seed.y)+.156*sin(19.92*q.y+1.493*seed.z)+.025*(tissue-.5)+warp;
            float fracture=fb(vec2(11.51*x,23.*v)+seed.z*13.51);
            float wear=.373+.727*S(.216,.692,fracture+.114*(tissue-.39));
            float grooves=rule(lon,.116)*wear;
            float ribs=rule(lon*.331,.087)*wear;
            float barphase=112.*v+.271*sin(9.3*x)+.28*seed.z+.068*sin(19.*x);
            float bars=rule(barphase+.3*fracture,.168)*wear;
            float subribs=rule(3.*lon,.156)*rule(barphase*1.73,.283);
            float space=abs(fract(lon+.5)-.5);
            float trench=bell((space-.31)/.123);
            float cutin=bell((space-.175)/.061)*wear;
            float hole=bell((space-.44)/.239)*bell((fract(barphase)-.5)/.28);
            float stripe=fb(vec2(lon*5.71,v*9.13));
            float front=bell((lip-.098-.037*sin(3.64*x0-1.77*v))/.126);
            float light=.357+.279*front+.13*seed.z;
            float bg=.153+.115*seed.x+.114*stripe+.087*grain+.127*fracture;
            float shell=bg+light*(.234*grooves+.078*ribs+.087*bars+.121*subribs+.132*cutin-.135*hole*wear);
            shell*=1.-.173*trench*wear;
            shell+=.176*bell((q.y+.21+seed.x*.099+.041*x)/.069);
            shell*=.55+.166*seed.z+.301*pow(1.-.91*min(1.,r),.49)+.241*front;
            shell*=.891+.249*tissue+.163*sin(21.6*s-8.2*v);
            shell+=.19*bell((d-.004)/.004)+.127*bell((d-.014)/.005);
            shell*=1.-.522*S(.134,.317,lip);
            float band=.359*seed.z+.268*seed.y+.38*sin(3.68*x0+.291*k+.64)+.135*x+.26*front;
            float local=clamp(band,.0,1.);
            float fold=lip-.186-.051*x-.083*seed.z;
            float grain0=fb(vec2(lon*1.19,v*73.1));
            float pol=.4+.42*sin(12.6*fold+3.047*seed.x+1.22*phase)+.23*stripe;
            vec3 jade=mix(vec3(.147,.361,.291),vec3(.316,.637,.551),pol);
            vec3 copper=mix(vec3(.616,.237,.132),vec3(1.129,.871,.419),pol);
            vec3 clay=mix(jade,copper,S(.346,.926,local));
            float optics=.269+.698*pow(sat(pol),2.);
            vec3 hue=mix(vec3(.728,.63,.426),clay,.842);
            hue+=vec3(.332,.331,.241)*front*(.48+.381*optics);
            vec3 cap=shell*hue;
            cap+=vec3(.274,.321,.251)*grooves*front*optics*(.41+.387*stripe);
            cap+=.133*vec3(.943,.887,.633)*cutin*front*grain0;
            float contact=bell((d+.018)/.022);
            cap+=vec3(.287,.273,.219)*(.31+.64*seed.z)*wear*bell((lip-.023)/.019);
            cap+=.183*vec3(.996,.561,.178)*bell((lip-.013)/.0037)*(.32+.69*grain0);
            cap+=.117*vec3(.971,.84,.71)*grainSpots(vec2(lon*1.71,v*181.),.201,28.5);
            cap*=.864+.131*creases+.112*fracture;
            result0*=1.-.537*contact*occlusion;
            result0=mix(result0,cap,cover0*.959);
            occlusion=max(occlusion,cover0);
        }
    }
    return result0+.063*(grain-.511);
}
