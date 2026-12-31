vec3 disp(vec2 p){
    vec3 a=textureLod(plate,v_uv,0.).rgb;
    vec3 b=textureLod(plate,v_uv,2.32).rgb;
    vec3 c=textureLod(plate,v_uv,4.87).rgb;
    float w=fb(3.6*p+vec2(-.023,.016)*u+1.33);
    float y=p.y-.29*p.x*p.x-.056;
    vec3 base=mix(vec3(.009,.017,.025),vec3(.145,.161,.132),w*w*1.37);
    base+=.059*bell((y-.26)/.234)*vec3(.64,.71,.57);
    base+=.051*fb(26.*p+18.9);
    base+=vec3(.148,.139,.115)*grainSpots(p*6.8+vec2(-.151,.21)*u,.122,59.);
    base+=vec3(.261,.232,.144)*grainSpots(p*41.06+vec2(-1.11,.721)*u,.075,103.);
    float flash=.066*smoothstep(.63,.96,u);
    float shaft=bell((p.x+.284*p.y+.24)/.397);
    float fleck=grainSpots(p*126.+vec2(-2.2,1.31)*u,.083,20.);
    vec3 fibres=.87*a+.36*b+.215*c;
    vec3 col=.985*(1.-exp(-1.29*fibres));
    col+=vec3(.202,.231,.263)*flash*shaft*(.173+1.25*col+fleck);
    float glow=bell((y-.011)/.163);
    col+=.173*flash*vec3(.372,.625,.781)*glow*(.667+.521*shaft+.393*w);
    float down=S(-.03,.049,y);
    float stem=fb(vec2(76.*atan(p.x,1.73-p.y),7.*y)+2.41*w+vec2(-1.34*u,.001));
    float silk=fb(vec2(163.*atan(p.x,1.73-p.y),12.*y)-.77*u+1.27*stem);
    float bed=.131+.127*stem+.14*silk;
    col+=.78*base*max(.25,1.-col.g);
    col+=max(vec3(0.),bed-.096)*vec3(.771,.91,.812)*down*(1.-.72*col.g)*(.66+.61*w);
    return col;
}
