#version 430 core
in vec2 v_uv;
out vec4 result;
uniform sampler2D negative, noiseTex, meter;
uniform vec2 res;
uniform float frame, softness, bloom, raster, density, dispersion;
uniform int scene;
uniform float cameraFrame;
uniform vec3 emulsion;
const vec2 AR=vec2(1.77777777778,1.);
const float PI=3.14159265359;
float noise(vec2 p){return textureLod(noiseTex,p/1024.,0.).x;}
vec4 hashT(vec2 p){return textureLod(noiseTex,p/1024.,0.);}
vec3 gauge(vec2 uv,float lev){
    vec2 off=vec2(.65*exp2(lev))/res;
    vec2 a=off*vec2(.82,.395),b=off*vec2(-.395,.82);
    return .25*(textureLod(negative,uv+a,lev).rgb+textureLod(negative,uv-a,lev).rgb+
             textureLod(negative,uv+b,lev).rgb+textureLod(negative,uv-b,lev).rgb);
}
float lum(vec3 c){return dot(c,vec3(.254,.667,.079));}
void main(){
    vec2 p=v_uv;
    vec2 v=(p-.5)*AR;
    float ed=dot(v,v);
    float exposure=floor(cameraFrame);
    vec4 rng=texelFetch(noiseTex,ivec2(mod(exposure*vec2(493.,59.),1024.)),0);
    vec4 j0=hashT(vec2(14.2*rng.x+5.,p.y*874.+432.*rng.y))-.5;
    vec4 j1=hashT(vec2(6.*rng.z+14.,p.y*23.+rng.y*230.))-.5;
    float jitter=.00009*(j0.x+.65*j1.x+.74*(rng.z-.5));
    p+=emulsion.z*vec2(jitter + .000055*(rng.w-.5),.000065*(rng.x-.5));
    vec2 d=p-.5;
    p+=d*(ed-1.141)*.009;
    if(scene==1||scene==7||scene==8||scene==10)p+=d*((ed-.3)*.011-(ed-1.141)*.009);
    vec2 ab=dispersion*.0022*(.23+ed)*vec2(d.x+.16,d.y);
    float lod=log2(res.y/1080.);
    float soft=max(0.,lod*.64+softness);
    if(scene==1)soft+=.38*smoothstep(.0,.96,length(v));
    if(scene==3)soft+=.57*smoothstep(.12,.49,abs(v.y-.29*v.x*v.x-.096));
    if(scene==5)soft+=.99*smoothstep(.33,1.,length(v*vec2(1.,1.32)));
    if(scene==6)soft+=.7*smoothstep(.3,.94,length(v));
    if(scene==9)soft+=.37*smoothstep(.11,.55,abs(v.y-.29*v.x*v.x-.012));
    if(scene==11)soft+=.134+.61*smoothstep(.21,.93,abs(v.x+.061))+.441*smoothstep(.29,.62,v.y);
    if(scene==10)soft+=1.26*smoothstep(.11,.49,abs(v.y-.27*v.x*v.x-.06));
    if(scene==15)soft+=.01+.46*smoothstep(.1,.52,abs(v.y-.28*v.x*v.x-.04));
    if(scene==16)soft+=.19*smoothstep(.19,.53,abs(v.y-.21*v.x*v.x-.074));
    if(scene==17)soft+=.21+1.79*smoothstep(.106,.583,abs(v.y-.294*v.x*v.x-.087))+.35*smoothstep(.45,.89,abs(v.x+.104));
    if(scene==18)soft+=.3;
    vec3 base=vec3(textureLod(negative,p+ab,soft).r,textureLod(negative,p,soft).g,textureLod(negative,p-ab,soft).b);
    vec3 blur=gauge(p,max(0.,lod+softness+1.25));
    vec3 glow=gauge(p,max(lod+3.85,0.));
    vec3 haze=gauge(p,max(lod+5.45,0.));
    vec3 c=mix(base,blur,.20);
    c+=bloom*(.079*glow*glow+.098*haze*haze+.046*blur*blur);
    c+=bloom*vec3(.13,.038,.009)*max(0.,lum(blur)-.56);
    // Expose each field for the otherwise transparent walls, not for the
    // surrounding medium. Deep colours in the middle values and ivory whites.
    const vec3 bath[20]=vec3[](
        vec3(.029,.094,.132), vec3(.128,.129,.096), vec3(.207,.096,.077),
        vec3(.042,.127,.183), vec3(.202,.079,.064), vec3(.118,.138,.088),
        vec3(.029,.096,.199), vec3(.034,.129,.143), vec3(.033,.118,.114),
        vec3(.121,.142,.092), vec3(.086,.167,.085), vec3(.149,.117,.076),
        vec3(.179,.142,.095), vec3(.176,.052,.084), vec3(.098,.084,.168),
        vec3(.054,.142,.118),vec3(.17,.077,.047),vec3(.189,.107,.056),
        vec3(.031,.121,.129), vec3(.029,.094,.132));
    const float scale[20]=float[](.923,.842,.812,.961,.887,.96,.892,.92,.85,.949,
                  .883,.919,.843,.876,.914,.951,.91,.866,.856,.923);
    vec3 safetyGate=c;
    c=c*emulsion.x+vec3(emulsion.y);
    float gray=max(0.,lum(c));
    float a=clamp(gray,0.,1.);
    float amt=4.*a*(1.-a);
    vec3 b=bath[scene];
    // Brief dye shifts are part of individual plates. Form and action lead in
    // all other pairs. No added frames and no superimposed image dissolves.
    if(scene==2)b=mix(b,bath[3],.45*smoothstep(47.,51.,frame));
    if(scene==3)b=mix(bath[2],b,.62+.38*smoothstep(51.,54.,frame));
    if(scene==5)b=mix(b,bath[6],.771*smoothstep(88.,91.,frame));
    if(scene==6)b=mix(b,bath[7],.53*smoothstep(103.,106.,frame));
    if(scene==7)b=mix(bath[6],b,.49+.51*smoothstep(107.,111.,frame));
    if(scene==8)b=mix(b,bath[9],.43*smoothstep(125.,128.,frame));
    if(scene==11)b=mix(b,bath[12],.64*smoothstep(161.,165.,frame));
    if(scene==13)b=mix(bath[12],b,.49+.51*smoothstep(191.,196.,frame));
    if(scene==15)b=mix(b,bath[16],.44*smoothstep(222.,226.,frame));
    if(scene==18)b=mix(b,bath[19],.65*smoothstep(252.,256.,frame));
    vec3 stain=(b-lum(b))*(.057+.937*amt);
    vec3 pigment=c-gray;
    float peak=max(max(abs(pigment.r),abs(pigment.g)),abs(pigment.b));
    pigment*=min(.242,.042/(peak+.0001))*(.21+.79*amt);
    if(scene==12||scene==0||scene==19)pigment*=.1;
    if(scene==18)pigment=clamp((c-gray)*.69,vec3(-.17),vec3(.18));
    float printL=gray*(.438+.588*smoothstep(.0,1.,a));
    if(scene==6)printL+=.028*(1.-a);
    if(scene==9)printL+=.018*(1.-a);
    if(scene==19||scene==0)printL=gray*(.572+.437*smoothstep(.0,1.,a));
    vec3 chrom=stain+pigment;
    chrom*=min(1.,.79*printL/max(.0005,max(-chrom.r,max(-chrom.g,-chrom.b))));
    c=scale[scene]*(vec3(printL)+chrom);
    // Let the mechanical gate expose the full strip. Luminance is matched
    // to the earlier printer. Only the dye strength has been backed off.
    if(scene==12) c=.967*mix(vec3(lum(safetyGate)),safetyGate,.85)*emulsion.x+emulsion.y;
    if(scene==11) c=mix(vec3(lum(safetyGate)),safetyGate,.677)*.996;
    if(scene==13){
        c=.937*mix(vec3(lum(safetyGate)),safetyGate,.746)*emulsion.x;
    }
    if(scene==14) {
        c=mix(vec3(lum(safetyGate)),safetyGate,.763)*.891;
    }
    if(scene==15||scene==16) {
        c=mix(vec3(lum(safetyGate)),safetyGate,scene==15?.858:.831);
    }
    if(scene==2){
        vec3 rough=mix(vec3(lum(safetyGate)),safetyGate,.436);
        c=.78*c+.22*(rough*emulsion.x)*.863;
    }
    if(scene==17) {
        c=mix(vec3(lum(safetyGate)),safetyGate,.768)*1.023;
    }
    if(scene==9){
        c=.85*mix(vec3(lum(safetyGate)),safetyGate,.61);
        c*=vec3(1.042,1.017,.91);
    }
    if(scene==6||scene==18){
        // The optics distort the emulsion and the register by an equal amount.
        bool detector=scene==6;
        float inkLod=max(0.,log2(1728./res.y)-.084);
        vec4 mask=textureLod(meter,p,inkLod);
        vec4 near=textureLod(meter,p,inkLod+1.13);
        vec4 softInk=textureLod(meter,p,inkLod+3.24);
        vec4 ss=textureLod(meter,p+vec2(.0019,-.0026),inkLod+.22);
        vec4 marks=.802*mask+.198*near;
        vec3 gold=detector?vec3(.395,.056,.059):vec3(1.046,.589,.239);
        vec3 readable=detector?vec3(.879,.949,1.056):vec3(1.111,1.076,.979);
        vec3 accent=detector?vec3(.782,1.056,.641):vec3(.192,.943,.732);
        c=mix(vec3(lum(safetyGate)),safetyGate,detector?.856:.806);
        c*=detector?1.017:.941;
        if(detector) {
            vec2 chip=(p+vec2(.00017*j1.x,.00013*j0.x))*res;
            float pore=.5+.5*cos(chip.y*.87+6.*j0.x);
            c+=vec3(.016,.043,.128)*(.393+.723*c.b);
            c*=1.-.832*marks.a;
            marks.r*=.956;
            marks.g*=.827+.15*pore;
        }else c*=1.-.547*marks.a;
        c*=1.-.251*ss.g;
        c=mix(c,readable,marks.g);
        c=mix(c,gold,marks.r);
        c=mix(c,accent,marks.b);
        c+=(detector?.133:.221)*(gold*softInk.r+readable*softInk.g+accent*softInk.b);
    }
    c*=1.-.16*ed;
    c*=1.+(rng.x-.5)*.009*emulsion.z;
    // The scanner's phosphor and a trace of gate noise are below the type pass.
    float lineY=(v_uv.y+.000046*rng.z)*394.;
    float lineX=(v_uv.x)*687.;
    float dx=clamp(res.x/687.-1.,0.,1.),dy=clamp(res.y/394.-1.,0.,1.);
    float screen=.065*cos(6.28318*lineY)*dy+.045*cos(6.28318*lineX)*dx;
    screen+=.023*cos(6.28318*lineY)*cos(6.28318*lineX)*dy*dx;
    c*=1.+raster*(screen+.026*j0.x+.014*j1.x);
    if(scene==6) c*=1.+.089*cos(v_uv.y*6.283185307*301.)+.071*cos(v_uv.x*6.283185307*502.);
    c+=raster*vec3(.010,-.002,-.008)*dx*sin(6.28318*lineX);
    c+=vec3(.011,.0095,.012);
    // Filmic shoulder without lifting the blacks on non-exposed parts.
    c=min(c,.78)+.221*(1.-exp(-max(vec3(0.),c-.78)/.24));
    // Keep the scanner's black floor warm. The final frames stay exposed.
    if(scene==0||scene==19) {
        c+=vec3(.007,.002,.004)*(1.-smoothstep(.09,.46,c.g));
        c+=.007*raster*hashT(p*vec2(738.,402.)+rng.xy).r;
    }
    vec2 seed=vec2(712.*rng.x,769.*rng.z);
    vec2 uv0=p*vec2(2350.,1320.);
    vec4 grainA=hashT(uv0+seed)-.5;
    vec4 grainB=hashT(p*vec2(1191.,670.)+seed.yx)-.5;
    vec4 grainC=hashT(p*vec2(431.,233.)+seed*1.7)-.5;
    vec4 grainD=texelFetch(noiseTex,ivec2(mod(gl_FragCoord.xy+floor(seed)*2.,1024.)),0)-.5;
    vec4 grain=.54*grainA+.37*grainB+.22*grainC+.42*grainD;
    float L=clamp(lum(c),0.,1.);
    float amount=.033+.112*sqrt(L*(1.-L))+.011*L;
    // Some emulsion is fixed to the glass and some changes during exposure.
    vec4 stock=hashT(p*vec2(865.,483.)+vec2(197.,111.))-.5;
    grain=.74*emulsion.z*grain+(.53+.18*(1.-emulsion.z))*stock;
    vec3 e=(grain.rrr+.40*grain.gba+.32*grainC.gba)*amount;
    c+=e*density;
    c+=vec3(.004,.003,.002)*(.4+grainC.r);

    result=vec4(clamp(c,0.,1.),1.);
}
