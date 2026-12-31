vec3 disp(vec2 p){
    vec2 uv=p/AR+.5;
    vec3 a=textureLod(plate,uv,.0).rgb;
    vec3 b=textureLod(plate,uv,2.21).rgb;
    vec3 c=textureLod(plate,uv,5.48).rgb;
    float warp=fb(4.53*p+u*.037);
    float n=fb(uv*125.)-.47;
    vec3 col=vec3(1.)-exp(-2.384*(a+.72*b+.126*c));
    col*=.67+.35*warp+.13*n;
    vec3 bg=vec3(.033,.042,.049)*(.33+.99*warp+.32*n);
    bg+=vec3(.064,.074,.081)*bell((p.y-.06-.31*p.x*p.x)/.093)*(.4+.46*warp);
    vec3 film=bg+col*vec3(1.031,.998,.922);
    float st=length(p-vec2(0.,1.71))-1.65+.012*cos(9.4*p.x+.16)+.007*sin(15.23*p.x+.174*u);
    film+=vec3(.181,.174,.152)*exp(-abs(st)*14.)*(1.24+.56*warp);
    film+=vec3(.047,.046,.041)*(.28+.61*warp+.46*n);
    float d=-st;
    float wet=fb(vec2(13.*p.x,51.*d)+2.1*warp);
    film+=vec3(.118,.169,.189)*S(-.016,.008,d)*(.17+.61*wet+.186*warp);
    film+=vec3(.031,.04,.047)*bell((d-.117-.039*sin(p.x*8.41+u))/ .079);
    return film;
}
