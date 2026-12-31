// Negative space is a clear phase with a thin lower scattering layer.
vec3 disp(vec2 p){
    vec3 raw=textureLod(plate,v_uv,0.).rgb;
    vec3 mid=textureLod(plate,v_uv,1.89).rgb;
    vec3 haze=textureLod(plate,v_uv,3.51).rgb;
    float d=p.y-.081-.243*p.x*p.x-.056*sq(sq(p.x))+.018*sin(6.1*p.x+.74)-.007*cos(13.*p.x);
    float turn=.015*sin(6.3*p.x+1.22*u);
    float pearl=fb(vec2(4.13*p.x,9.83*d)+.046*u);
    float grain=fb(p*187.);
    float w=fb(vec2(31.04*p.x,92.7*d)-.098*u);
    float edit=.024*(pearl-.43)+.011*(w-.52)+.0021*grain;
    float uv=d-edit;
    vec3 stream=1.-exp(-(4.65*raw+1.61*mid+1.732*haze));
    float curve=.293+.203*pearl-.207*sq(sat(-uv*2.14))-.042*grain;
    float side=.137*bell((uv+.025)/.053);
    float fog=fb(p*5.03-.07*u);
    float tissue=.112+.14*fog+.091*grain+.06*w;
    tissue*=1.-.54*S(.023,.483,d);
    vec3 mint=vec3(.56,1.,.929);
    vec3 bg=mint*(curve+.053*bell((uv+.169)/.181)+side)*(.87+.241*fog);
    bg+=.627*stream;
    vec3 inside=vec3(.397,.637,.547)*tissue;
    float r=d-.167+.072*cos(4.1*p.x-2.3*d-.04*u)-.03*fog;
    float glass=bell(r/.012)+.347*bell((r+.032)/.063);
    inside+=.104*mint*glass+.218*mint*bell((d-.047-turn)/.039)*(.21+.55*w);
    inside+=.224*mint*grainSpots(p*64.1-.21*u,.153,77.);
    inside+=.084*mint*fb(vec2(7.1*p.x,27.36*d)+1.63*pearl);
    // The stream leaves the lower gel optically still. Capillary tracks,
    // trapped foil inclusions, and the second interface remain underneath.
    vec2 q=vec2(p.x+.016*u,d+.007*u);
    float salt=fb(q*vec2(23.4,39.1)+.73*fog);
    float stained=fb(q*vec2(5.4,14.89)+1.296*salt);
    float pits=grainSpots(q*27.36+.27*salt,.279,92.)+.69*grainSpots(q*82.81,.197,11.);
    float film=bell((r+.028+.022*salt)/.0085);
    float stain=fb(q*vec2(117.,42.7)+.94*stained+.47*salt);
    float twig=ridges(q*vec2(31.43,14.18)+1.037*stained+.36*w);
    inside+=mint*(.095*twig+.071*film+.259*pits+.117*stained-.028);
    inside*=.734+.21*stain+.352*salt;
    bg+=mint*.143*sq(stained)+.133*stream*salt;
    vec3 col=mix(bg,inside,S(-.007,.003,uv));
    col*=1.-.74*bell(uv/.0093)-.41*bell((uv+.027)/.0097);
    col+=.07*(grain-.467);
    return col;
}
