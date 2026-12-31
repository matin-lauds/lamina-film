// Polarised crystallisation between two optical flats. Branches develop
// outwards from the contact line, with no sliding texture or light sweep.
uniform sampler2D crystal;

vec2 develop(vec4 plate,float time){
    vec2 light=plate.yw;
    vec2 age=time-plate.xz/(light+.00021);
    return light*smoothstep(-.042,.031,age)*(.719+.281*exp(-abs(age)*6.73));
}
vec3 disp(vec2 p){
    vec2 a=p+vec2(.004,-.006)*u;
    float x=a.x;
    float d=a.y-.093-.284*x*x-.026*sin(6.14*x-.241)+.019*cos(16.7*x+1.18)-.009*sin(37.14*x);
    float fog=fb(a*5.143+.185);
    float fibres=fb(a*26.1+.40*fog);
    float high=fb(a*116.7+.124);
    float dye=fb(a*231.);
    float body=fb(vec2(7.2*x,14.3*d)+.72*vec2(fog,fibres));
    float level=log2(1968./res.y);
    vec2 shape=.021*(nv2(a*7.22+.32*fog)-.5)+.0062*(nv2(a*45.6)-.5)+.0018*(nv2(a*171.31)-.5);
    vec2 uv=vec2(.5)+(a+shape)*vec2(.5,1968./2212.);
    float time=.154+.859*u+.076*(body-.46)+.029*(fibres-.427);
    vec2 primary=develop(textureLod(crystal,uv,level-.32),time);
    vec2 secondary=develop(textureLod(crystal,uv,level+1.076),time);
    vec2 halo=develop(textureLod(crystal,uv,level+3.72),time);
    vec2 mineral=.86*primary+.613*secondary+.277*halo;
    float edge=d+.062*(body-.54)+.035*(fibres-.51)+.023*(high-.48);
    float sheath=bell((edge+.051)/.096);
    // A thin interference film on the far glass. Only the large grains
    // are resolved through the defocused field.
    float ss=atan(x,1.77-p.y)*1.78;
    vec2 rays=vec2(ss+.14*d+.091*sin(4.77*ss+2.11*d),d);
    float blue=fb(rays*vec2(81.,7.7)+.187*high+.041*body);
    float mote=fb(rays*vec2(138.,41.)+.349*blue);
    float planes=fb(rays*vec2(16.,3.7)+1.11*high+.41*fog);
    float stain=S(.34,.741,.41*planes+.36*blue+.24*mote);
    vec3 back=mix(vec3(.022,.018,.051),vec3(.152,.116,.217),fog*fibres+sheath*.39);
    vec3 polar=mix(vec3(.137,.226,.377),vec3(.658,.393,.197),S(.379,.772,planes+.232*(fog-.42)));
    back+=polar*stain*stain*.521*bell((edge+.224)/.193);
    back+=.052*(dye-.462);
    float middle=fb(vec2(ss*43.,edge*98.)+.346*body+.273*mote);
    float channels=fb(vec2(ss*21.,edge*15.)+1.213*middle+.657*body);
    float flake=grainSpots(a*163.14,.313,11.);
    float grain=S(.37,.659,.46*middle+.34*channels+.287*high+.047*flake);
    vec3 base=mix(vec3(.137,.081,.117),vec3(.761,.323,.134),grain);
    base+=vec3(.212,.187,.073)*bell((channels-.5)/.06)*(.24+1.14*fibres);
    base*=.736+.276*high+.349*dye;
    base+=vec3(.331,.191,.091)*flake;
    vec3 seed=mix(back,base,S(-.006,.031,edge+.047*(high-.51)+.063*(middle-.467)));
    vec3 hot=mix(vec3(.792,.292,.108),vec3(1.031,.794,.523),.28+.67*high+.13*planes);
    vec3 far=mix(vec3(.319,.248,.393),vec3(.874,.499,.237),S(.37,.651,body));
    seed+=mineral.x*far*(.496+.266*fibres+.287*dye);
    seed+=hot*(.821*mineral.y+.129*halo.y)*(.773+.31*high+.191*dye);
    seed+=.13*hot*sheath*mineral.x;
    seed+=.061*high*grain;
    return seed*(.956-.13*S(.166,.921,max3(seed)));
}
