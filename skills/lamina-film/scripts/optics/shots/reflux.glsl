// A pair of translucent phases in a thin microfluidic chamber. Projected
// paths show a recirculating eddy above the inclined meniscus. The lower
// fluid retains a weak record of the shear at different depths.
vec3 disp(vec2 p){
    float R=1.81;
    vec2 h=arc(p,R,vec2(-.013,.072));
    float d=h.y-.022*sin(p.x*6.23+.18)-.017*cos(4.55*p.x-1.3);
    float s=h.x;
    float small=fb(197.7*p+10.);
    float grain=fb(504.1*p+.014*u);
    float coarse=fb3(vec3(p*13.2,.227*u));
    float froth=fb3(vec3(p*91.4,.48*u));
    float hot=bell((s+.427+.007*u)/.11)+.408*bell((s-.074)/.101)+.27*bell((s-.514)/.157);
    float upper=.009+.017*small;
    float height=-d;
    upper+=.102*exp(-max(0.,height)*6.13)*(.28+coarse)*(.41+.69*hot);
    float edge=d+.022*(coarse-.43)+.003*(small-.5);
    float corona=.134*exp(-max(0.,height)*22.)*(.74+.74*hot)*(.41+coarse);
    corona+=.14*bell((edge+.003+.003*hot)/.011)*(.31+1.11*froth);
    float warm=bell((s+.298)/.391)*(.38+.7*small);
    vec2 uv=v_uv+.012*(nv2(p*11.1+coarse*.45)-.5)+.0054*(nv2(p*47.+.5*froth)-.5);
    vec3 raw=textureLod(plate,uv,0.).rgb;
    vec3 high=textureLod(plate,uv,1.92).rgb;
    vec3 low=textureLod(plate,uv,4.71).rgb;
    float w=dot((raw*1.23+.41*high+.123*low),vec3(.31,.54,.15));
    float cloud=fb3(vec3(s*13.9,d*16.4,.213*u));
    float plume=(1.-exp(-w*1.21))*(.182+1.05*cloud+.59*small);
    plume+=.044*low.g*(.11+.86*froth);
    float shift=.057*sin(6.214*s+3.8*d-1.12*u)+.052*(coarse-.421);
    float deep=d-.37*s*s+.044*cos(3.41*s-8.911*d+.527*u);
    float eta=d+.013*sin(5.771*s-7.216*d-.481*u)+shift*smoothstep(.0,.27,d);
    float wave=sin(11.26*eta+1.92*sin(6.1*s-.72*u)+.423*coarse);
    float fil=fb(vec2(7.8*s,69.*eta)+.52*cloud-.384*u);
    float tight=fb(vec2(13.54*s,228.*eta)-.145*u+.437*coarse);
    float curl=bell((wave+.35)/.189);
    float shade=.094+.142*fil+.213*tight+.077*coarse+.112*(small-.5);
    shade+=.139*sq(.5+.5*wave)+.132*curl*(.14+.72*fil);
    shade*=.76+.319*warm+.271*bell(d/.361);
    shade+=.231*hot*bell((d-.015)/.13)*(.24+1.17*fil);
    shade+=.124*bell((eta-.042)/.023)*(.32+.61*coarse);
    shade*=1.-.25*bell((eta-.023)/.009);
    float mask=S(-.004,.002,edge);
    vec2 spin=vec2(1.4*s,eta*.86-.12);
    float a0=fb(spin*vec2(7.1,18.6)+1.34*cloud+.33*coarse+.064*u);
    float a1=fb(vec2(s*42.,eta*121.)+2.11*a0+.47*cloud+.086*u);
    float a2=fb(vec2(s*91.,eta*361.)+1.76*a1+.78*a0);
    float boil=ridges(vec2(7.7*s,13.3*eta)+1.15*a0+.333*a1);
    float outflow=bell((s+.331+.41*eta)/.189)+.414*bell((s-.343-.39*d)/.23);
    shade+=.185*(boil-.27)+.138*(a1-.49)+.14*(a2-.47);
    shade+=.156*bell((a0+.27*a1-.73)/.044)*outflow;
    shade+=.121*bell((a2-.543)/.071)*boil;
    shade*=.79+.19*a0+.171*cloud;
    float v=mix(upper+corona,shade,mask);
    v+=.24*bell(edge/.003)*(.15+.69*small);
    v+=plume*(1.-S(.0,.006,d));
    v+=.035*hot*bell(edge/.068);
    v+=.118*pow(max(0.,hot),2.)*bell((d+.011)/.036);
    return vec3(v)*vec3(1.128,1.,.882);
}
