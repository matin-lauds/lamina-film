// Phase contrast on a curved, transparent epidermis. Displaced lamellae,
// a darker lumen and scattering in the liquid above the slide are separate.
vec3 disp(vec2 p){
    float k=floor(frame)-92.;
    float z=u*.58;
    float wob=.0021*(h1(k*9.73)-.5);
    float x=p.x+.016*sin(4.2*u)+.096*u;
    vec2 a=p+vec2(.028*u,.009*u);
    float mist=fb3(vec3(a*vec2(4.,6.1),3.+z));
    float slow=fb3(vec3(a*13.35,.07*k+7.31));
    float suspended=fb3(vec3((a+.011*sin(p.y*4.+k*.47))*vec2(29.,24.),8.41+k*.228));
    float det=fb3(vec3(vec2(67.,78.)*a,.249*k+91.1));
    float grains=n2(411.*p+k)-.5;
    float radius=.049+.265*x*x+.037*sq(sq(x))+.0072*cos(9.14*x+u)
           -.019*sin(4.3*x+u*.67)-.006*cos(15.32*x+.81)+wob;
    float d=p.y-radius-.009*(slow-.49)-.0046*(det-.47);
    float s=atan(x,1.79-p.y)*1.72;
    float sampleA=.119+.247*mist+.259*suspended+.163*(det-.5)+.051*grains;
    float dust=pow(max(.0,suspended),2.)*.24;
    float diffuse=.192*bell((d+.036)/.211);
    vec3 blue=vec3(.184,.322,.714), pearl=vec3(.777,.898,1.04);
    vec3 fluid=blue*sampleA+.342*dust*pearl;
    fluid+=vec3(.147,.262,.462)*diffuse+.052*(det-.45);
    vec2 q=vec2(s+.024*cos(13.34*d+z)+.012*sin(31.*d+1.4*slow),
              d+.028*cos(s*7.16-.71)-.007*sin(24.1*s+z));
    q+=.032*(nv2(q*9.8+.7*mist+z*.31)-.5)+.0046*(nv2(q*71.3)-.5);
    vec2 uv=vec2(q.x+.351*q.y,q.y);
    float clumps=fb3(vec3(uv*vec2(8.,5.1),1.2+z));
    float cells=fb3(vec3(uv*vec2(11.13,7.14)+.34*clumps,5.15+z));
    float fil=fb3(vec3(uv*vec2(31.,14.)+.673*clumps,12.013+.82*z));
    float bright=bell((cells-.518)/.105);
    float shadow=bell((cells-.42)/.054);
    float m=.084+.24*clumps+.31*fil+.284*bright-.145*shadow;
    m+=.151*S(.35,.801,cells)+.16*(slow-.46)+.18*(suspended-.51);
    m*=.845+.135*cos(21.14*uv.y+4.3*mist);
    float clusters=grainSpots(uv*vec2(14.,17.),.191,2.)*.466;
    clusters+=.34*grainSpots(uv*vec2(20.,29.)+.442,.20,21.7);
    float grain=fb3(vec3(a*vec2(42.,45.),.12*k+18.39));
    vec3 cell=mix(vec3(.058,.099,.223),vec3(.39,.62,.947),m);
    cell+=pearl*(clusters*.78+.157*sq(grain)+.096*(det-.55));
    float lip=d+.005*sin(21.*s+1.31*u)+.0082*(mist-.48);
    float t=.068+.021*sin(8.6*s+z)+.015*cos(4.62*s+.134)+.012*slow;
    float gap=bell((lip-.018)/.018)+.47*bell((lip-.057)/.014);
    float wall=bell((lip-.002)/.006)+.324*bell((lip-.045)/.004);
    float coat=bell((lip+.018)/.029)+.65*bell((lip+.032)/.071);
    float lamina=bell((lip-t-.007*fil)/.009)+.57*bell((lip-t-.016)/.004);
    vec3 col=mix(fluid,cell,S(-.002,.004,d));
    col*=1.-.59*gap;
    col+=pearl*(.249*wall+.367*coat*(.637+.644*grain)+.308*lamina*(.391+.78*fil));
    col+=.041*(grains+det-.53);
    return col;
}
