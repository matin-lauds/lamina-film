// A microscopically thin, draining film. Phase delay is a property of
// thickness. Fine and coarse colours travel with the moving lamellae.
vec2 bendFilm(vec2 p,vec2 centre,float strength,float width,vec2 ratio){
    vec2 d=(p-centre)*ratio;
    float turn=strength*exp(-dot(d,d)/(width*width));
    return centre+rot(turn)*d/ratio;
}
vec3 disp(vec2 p){
    float z=u-.47;
    float x=p.x+.049-.021*z;
    vec2 a=vec2(x,p.y);
    float wide=fb(a*4.1+.417);
    float coarse=fb(a*27.6+.31*wide);
    float dust=fb(a*218.);
    float edge=.061+.251*x*x+.061*sq(sq(x))+.026*cos(5.42*x+.28)-.011*sin(7.16*x-.57)
                     -.037*(wide-.467)+.0051*(coarse-.47);
    float d=p.y-edge;
    float s=atan(x,1.732-p.y)*1.734;
    float signal=fb(vec2(3.1*s,9.74*d)+.31*wide);
    vec2 q=vec2(s,d);
    float fog=bell((d+.034)/.133);
    float early=bell((s+.394)/.41);
    vec3 background=mix(vec3(.038,.041,.064),vec3(.198,.113,.167),.68*wide+.19*signal);
    background+=vec3(.211,.097,.045)*fog*(.129+.91*early);
    background+=.044*(dust-.431);
    float air=fb(a*42.91+.4*coarse);
    background+=.054*vec3(.841,.567,.349)*pow(air,.68);
    float ripple=d+.0129*cos(6.3*s-1.19*z)+.011*sin(3.94*s+z)+.007*(coarse-.414);
    // The film folds back over a second, out-of-focus layer at its rim.
    vec2 v=q+vec2(-.068*z,.023*z);
    v.y+=.147*sin(4.029*v.x+.47*v.y+.22*z)+.035*sin(7.39*v.x-5.1*v.y+z*.26);
    v=bendFilm(v,vec2(-.249,.174),1.374+.291*z,.246,vec2(.732,1.));
    v=bendFilm(v,vec2(.263,.259),-1.88-.42*z,.216,vec2(.727,1.));
    v=bendFilm(v,vec2(.618,.139),1.32+.312*z,.154,vec2(.901,1.));
    v=bendFilm(v,vec2(-.616,-.126),-.743+.089*z,.185,vec2(.81,1.11));
    float low=fb(v*vec2(5.18,10.12)+4.26);
    float a1=fb(v*vec2(4.17,51.1)+1.27*low);
    float a2=fb(v*vec2(13.13,166.)+.54*low+.73*a1);
    vec2 vect=v+vec2(.01*sin(8.*v.x+4.*v.y+low),.046*(low-.536)+.004*(a1-.41));
    float field=vect.y+.041*cos(vect.x*5.6-2.24*vect.y+.981)+.037*(a1-.47);
    float phi=field*13.271+1.13*low+.124*(a2-.49)+.021*(air-.531);
    float phase=phi+.109*sin(2.069*phi+.64);
    vec3 waves=(.5+.5*cos(vec3(3.752,4.4,5.789)*phase+vec3(1.23,1.11,-1.1)));
    float soft=cos(7.28*phase-.618);
    float sharpen=bell((soft-.277)/.291);
    float inner=.22*early+.54*a1+.342*a2;
    float halfTone=fb(vec2(31.17*vect.x,267.*field)+1.32*low+.24*a1);
    vec3 dark=vec3(.197,.051,.056);
    vec3 red=vec3(.614,.136,.035);
    vec3 peach=vec3(.963,.523,.178);
    vec3 nacre=vec3(.297,.397,.514);
    vec3 dye=mix(dark,red,.26+.65*waves.r+.142*low);
    dye=mix(dye,peach,waves.g*(.28+.71*early)*(.411+a2));
    dye=mix(dye,nacre,(1.-waves.g)*waves.b*.623);
    dye*=.437+.45*a1+.49*halfTone+.24*inner;
    dye+=vec3(.122,.103,.073)*sharpen*(.43+.61*early);
    dye+=vec3(.13,.119,.068)*bell((a2-.63)/.06)*(.251+.796*early);
    dye*=.82+.211*wide;
    float blur=fb(vec2(5.2*s,131.4*ripple)+.752*wide+.224*a1);
    float boundary=bell((ripple+.019-.018*low)/.018)+.421*bell((ripple-.038)/.023);
    float glint=bell((ripple-.004)/.0053);
    vec3 film=mix(background,dye,S(-.006,.008,ripple));
    film+=vec3(.594,.255,.086)*boundary*(.126+.693*blur+.09*halfTone);
    film+=vec3(.212,.161,.077)*glint*(.247+wide+.214*low);
    film+=vec3(.186,.204,.083)*bell((d-.061-.091*a1)/.046)*(.124+.821*early)*a2;
    film+=.134*vec3(.923,.438,.261)*fog*(.51+.89*blur);
    return film*(.927+.171*dust+.091*coarse);
}
