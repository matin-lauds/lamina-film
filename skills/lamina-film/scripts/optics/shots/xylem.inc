// An optical section through the transparent wall of a conducting element.
// The spiral has a near and a far half. Their projected pitch and apparent
// thickness change with depth as focus passes through the vessel lumen.
vec4 conductor(vec2 m, float bundle, float t0){
    float k=bundle;
    float x=m.x;
    float variance=fb(m*vec2(16.3,32.63)+vec2(k,4.716));
    float grain=fb(m*vec2(85.3,157.31)+k*5.731);
    float dot0=n2(362.3*m+4.71);
    float phase=x*(k<1.?32.56:43.34)+.691*sin(8.764*x+2.34*k)+.206*sin(24.91*x+.471*k)+k;
    phase+=.489*(variance-.5)+.13*(grain-.5)+.761*fb(vec2(3.19*x,17.1*m.y)+.38*variance)+.011*dot0;
    float h=m.y+(variance-.5)*.0033+.0011*(grain-.45);
    float width=(k<1.?.0347:.0166)*(1.+.136*sin(x*7.871+k*1.7)+.121*cos(x*23.91-k)+.163*(variance-.501));
    float yy=h/width;
    float margin=1.-abs(yy);
    float mask=S(-.152,.023,margin);
    if(mask<.0001)return vec4(0.);
    float zz=sqrt(max(0.,1.-yy*yy));
    float theta=atan(clamp(yy,-1.,1.),max(.001,zz))/TAU;
    float turn=1.031+.532*sin(x*9.73-1.71);
    float front=fract(phase-theta-turn*yy*.418+.5)-.5;
    float back=fract(phase+theta+turn*yy*.361)-.5;
    float zcam=.42+.529*sin(x*4.31+1.34)-.63*t0;
    float dev=abs(zz-zcam);
    float dfar=abs(-zz-zcam);
    float a=.105+.041*variance+.056*dev+.032*k;
    float b=.091+.036*variance+.078*dfar+.042*k;
    float ri=bell(front/a);
    float ro=bell(back/b);
    float narrow=bell((front+.071)/(.046+.041*dev));
    float shade=bell((front-.128)/(.071+.061*dev));
    float under=bell((back+.037)/(.076+.077*dfar));
    float bright=bell((margin-.011)/.049)+.37*bell((margin-.117)/.042);
    float edge=bell((margin-.084)/.176);
    float phaseOffset=.4+.6*fb(m*vec2(16.,47.)+.862);
    float absorption=(.072+.078*zz+.065*grain+.023*dot0+.038*variance);
    float relief=(.537*ri+.163*narrow-.213*shade)*(.36+.71*bell(dev/1.017));
    relief+=(.424*ro+.221*under)*(.31+.731*bell(dfar/1.13));
    relief*=.812+.25*grain+.088*dot0;
    float etch=fb(vec2(phase*3.16+2.*theta,yy*8.81));
    float threads=fb(vec2(x*27.,yy*32.18+.79*variance));
    float power=absorption+.104*edge+.219*bright+.171*(etch-.5)+.084*(threads-.5);
    power+=relief*(.57+.4*variance)*(.81+.25*zz);
    power+=.053*bell((margin-.172)/.006);
    // Opposing optical fringes on the lower and upper walls.
    vec3 c=mix(vec3(.51,.247,.248),vec3(1.248,.749,.443),S(.135,.64,power));
    c=mix(c,vec3(1.075,.941,.763),S(.519,.819,power));
    c=mix(c,c.bgr*vec3(.811,.967,1.04),.45*S(-.9,.8,yy)*S(.13,.56,relief));
    vec3 val=c*power;
    val+=vec3(.554,.152,.075)*bright*(.13+.121*variance);
    val+=.154*vec3(.974,.817,.631)*narrow*phaseOffset;
    val+=vec3(.194,.32,.39)*S(.72,1.,-yy)*edge;
    float incident=.77+.36*fb(m*vec2(16.31,7.728))+.24*dot0-.214*grain;

    val=mix(val,val.bgr*vec3(.961,1.11,.931),.31+.57*S(-.67,.32,x));
    return vec4(val*incident,mask);
}

// Micropapillae of the petal epidermis. Points are stratified in native tissue
// space, then displaced through the full membrane before the focal projection.
vec4 epidermis(vec2 p, float depth){
    vec2 base=floor(p);
    vec2 f=fract(p);
    vec3 h=vec3(0.);
    vec2 pt=vec2(.0);
    float r0=1.e5,r1=1.e5,r2=1.e5;
    for(int i=-1;i<=1;i++)
    for(int j=-1;j<=1;j++){
        vec2 of=vec2(float(i),float(j));
        vec3 q=h3(vec3(base+of,17.42+depth));
        vec2 a=f-of-(q.xy*.81+.095);
        float rr=length(a);
        rr*=1.+.084*(q.z-.5);
        if(rr<r0){
            r2=r1;r1=r0;r0=rr;h=q;pt=a;
        }else if(rr<r1){
            r2=r1;r1=rr;
        }else r2=min(r2,rr);
    }
    float edge=.473*(mix(r1,r2,.19*bell((r1-r2)/.115))-r0);
    float splits=bell((edge-.011)/.021)+.227*bell((edge-.038)/.016);
    float twin=bell((edge-.064)/.012);
    float zones=bell((edge-.09)/.08);
    float pap=length((pt-.203*(h.xy-.5))*vec2(.81+.23*h.x,.808+h.z*.58));
    float ang=atan(pt.y,pt.x);
    float striation=fb(vec2(18.631*ang+4.971*pap,4.84*pap)+5.71*h.y);
    float glow=bell((pap-.111-.058*h.y)/.056);
    float pore=bell((pap-.061)/.031);
    float swell=.5*(1.-S(.038,.64,pap))+.5*S(.004,.33,edge);
    float ring=.44*glow-.271*pore;
    float fS=.764+.181*h.z;
    float ripples=(striation-.47)*S(.061,.348,pap)*(.27+.71*zones);
    float rad=.729*splits+.344*twin+.253*zones-.369*bell((edge-.029)/.012);
    return vec4(.094+.184*h.y+.126*swell+.237*ring+.65*ripples,
        rad*(.914+.34*h.z),fS*h.x,h.z);
}
