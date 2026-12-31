// Fluorescence at the cut edge of a petal. Three tissue layers with
// different optical axes share one mesh of channels with the false colour view.
#include "petal.inc"
#include "tissue.inc"
vec3 disp(vec2 p){
    float z=.108-.083*(1.-u);
    Petal h=sectionAt(p,z);
    float d=h.d;
    float s=h.s;
    float light=fb(3.81*p+.371);
    float g=fb(p*247.3);
    float haze=fb(p*13.2+.52*light);
    float flare=.051*bell((d+.037)/.173);
    vec3 burgundy=vec3(.173,.008,.031)*(.704+.392*light+.159*haze);
    burgundy+=vec3(.92,.053,.167)*(flare+.018*(g-.44));
    burgundy+=vec3(.031,.006,.008)*bell((d+.14+.19*haze)/.064)*(.14+.88*light);
    if(d<-.091)return burgundy;
    vec2 r=vec2(s+.184*d,d);
    float hi=fb3(vec3(p*vec2(93.,119.),.84*z+.016));
    float coarse=fb3(vec3(p*vec2(21.,41.),.499*z+.903));
    float y=d+.029*sin(6.8*s+2.5*d)+.061*(h.cells-.5);
    float bundles=fb(vec2(13.62*s,82.*y)+.361*coarse);
    float speck=grainSpots((p+vec2(.003*u,.002*u))*117.3,.17,67.021);
    float deep=S(.032,.573,h.signal);
    float vein=bell((h.vein-.442)/.139);
    float smoothCoat=bell((d-.023)/.023);
    vec2 flow=vec2(s-.37*d+.026*cos(5.76*s+6.1*d)+.067*sin(17.8*d+2.86*s+.14*u),y);
    flow+=.026*(nv2(flow*8.+.723*h.pigment)-.5)+.0076*(nv2(p*32.04+h.cells)-.51);
    vec3 arch=cells3(vec3((flow+vec2(.018*bundles,.044*h.cells))*vec2(6.86,6.08),
                  2.743+.891*d+.342*u+.217*h.pigment));
    vec3 pal=cells3(vec3((r+vec2(.012*hi,.034*h.pigment))*vec2(33.6,15.6),
                  1.904+.174*u+.108*coarse));
    vec3 gran=cells3(vec3(r*vec2(68.2,61.2),4.317+2.68*d+.21*u));
    float bridgeS=s+.071*sin(11.83*y+3.2*s+.076*u)+.421*d;
    float ph=5.06*bridgeS+.583*sin(8.16*s-.667)+.43*h.pigment;
    float tissue=bell((fract(ph+.5)-.5)/.084);
    float basement=.128+.054*cos(7.43*s+1.74)+.037*(h.scatter-.5);
    float wall=bell((d-.005)/.0056)+.322*bell((d-.026)/.0033);
    float rim=bell((d-basement)/.0092)+.48*bell((d-basement+.017)/.0062);
    float growth=bell((y-.257-.046*sin(13.*s+.521))/.033);
    float plate=bell((d-.061-.022*h.pigment)/.079);
    float bright=.478*pow(sat(arch.z),3.)+.426*arch.x+.061*arch.y;
    float skin=plate*(.125+.114*h.pigment+.127*bundles+.142*hi+.226*pal.x+.109*pal.y);
    float signal=.064+.32*deep+.19*sq(h.vein)+.124*bell((h.signal-.387)/.057);
    signal*=.571+.79*h.pigment;
    signal+=.145*(h.fil-.42)+.193*(hi-.523)+.061*vein;
    float lower=.318+.659*S(.024,.31,h.signal)+.17*coarse;
    signal*=lower;
    float ridge=(.153*tissue+.179*rim+.083*growth);
    float fine=bright*(.177+.301*lower)*(.31+.551*deep+.129*bundles);
    float layer=S(.031,.19,d);
    float disc=bell((pal.z-.457)/.117)*S(.31,.891,pal.y);
    float core=bell((arch.z-.37)/.119)*S(.32,.64,arch.y);
    float edgeCell=bell((pal.z-.16)/.118);
    float ink=signal*(.493+.561*layer)+.406*skin+.217*wall+.018*smoothCoat+ridge*(.32+.438*h.cells)+.777*fine;
    ink+=plate*(.167*pal.x+.114*edgeCell-.149*disc-.158*pal.y);
    ink+=.196*core*(1.-plate)+.114*arch.x;
    ink+=.117*gran.x*(.2+.781*deep)*(.71+.32*coarse);
    float lobes=bell((d-.21-.036*cos(s*14.31))/.078);
    ink*=1.-.288*lobes*(1.-arch.x);
    ink*=1.-.21*S(.227,.517,d);
    ink*=.904+.157*haze+.144*(g-.59);
    vec3 plum=vec3(.103,.004,.029);
    vec3 ruby=vec3(.56,.009,.114);
    vec3 rose=vec3(.947,.089,.231);
    vec3 ember=vec3(1.021,.529,.259);
    vec3 col=mix(plum,ruby,S(.054,.517,ink));
    col=mix(col,rose,S(.407,.889,ink));
    float warm=pow(sat(.026+.637*coarse+.183*pal.y+.47*h.vein),5.);
    col=mix(col,ember,.88*warm*S(.463,.782,ink));
    col+=vec3(.243,.15,.061)*plate*edgeCell*S(.562,.84,hi+.21*h.pigment);
    float cap=bell((y-.226-.081*sin(6.1*s-1.21)+.013*coarse)/.019);
    float line0=bell((y-.216-.081*sin(6.1*s-1.21)+.013*coarse)/.0035);
    col+=vec3(.274,.066,.042)*(.826*line0+cap)*(.281+.761*h.pigment)*bell((s+.082)/.617);
    col+=vec3(.34,.139,.097)*speck*deep;
    col+=vec3(.285,.041,.072)*wall*(.11+.56*coarse);
    col+=vec3(.039,.012,.019)*(g-.45);
    return mix(burgundy,col*.917,S(-.0028,.0041,d));
}
