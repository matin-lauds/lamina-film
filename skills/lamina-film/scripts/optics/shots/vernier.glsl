// A circular recording chart. Paper turns clockwise under an enamelled
// recording arm, leaving a thin oscillogram. The tip follows the same pen
// function as the ink that has already dried on the paper.
float record(float s) {
    float envelope=.26+.48*bell((s+.067)/.044)+.63*bell((s+.286)/.066);
    float signal=.047*sin(118.*s+.68*sin(21.*s))+.042*sin(156.*s+.44)+.004*sin(465.*s);
    signal+=.029*(n2(vec2(244.*s,5.81))-.52);
    // The needle strikes twice on the small excursions, then rebounds.
    float kick=.018*bell((s-.04437)/.00108)-.014*bell((s-.0475)/.00114)
              +.023*bell((s-.05166)/.00121)-.013*bell((s-.0553)/.0011);
    return .253+.043*sin(s*41.)+envelope*signal+kick;
}
float grid(float x,float w) {
    return 1.-S(w,w+max(.001,fwidth(x)),abs(fract(x+.5)-.5));
}
vec3 disp(vec2 p){
    float a=.017+.0154*u;
    vec2 q=p-vec2(.0,1.633);
    float s=atan(q.x,-q.y)+a;
    float h=1.605-length(q);
    vec2 v=rot(-a)*q+vec2(.0,1.633);
    float wear=fb(v*7.7);
    float paper=fb(v*179.)-.46;
    vec3 base=mix(vec3(.093,.301,.162),vec3(.56,.695,.434),.29+.671*S(-.39,.213,p.y)+.078*wear+.077*paper);
    base*=.93+.144*wear+.18*paper;
    base+=vec3(.151,.228,.198)*bell((p.y+.324-.06*sq(p.x))/.102)*(.59+.39*wear);
    float img=textureLod(plate,v/AR+.5,.24).g;
    float border=bell(h/.0047)+bell((h-.037)/.0026)+bell((h-.115)/.002);
    float ticks=grid(s/.0201,.052)*S(.001,.002,h)*(1.-S(.036,.038,h));
    float big=grid(s/.1005,.015)*S(.001,.002,h)*(1.-S(.05,.053,h));
    float rule=S(.116,.12,h)*(.19*grid((h-.115)/.032,.031)+.17*grid(s/.0201,.028)+.24*grid(s/.1005,.012)+.22*grid((h-.115)/.128,.008));
    float circle=S(.116,.118,h)*grid(s/.201,.006);
    vec3 ink=vec3(.027,.062,.038)*(.81+.72*wear+.4*paper);
    float line0=max(img,min(1.,border+ticks+big+.16*circle+rule));
    vec3 col=mix(base,ink,line0*.937);
    float x0=.024;
    float pos=x0+a;
    float mark=record(s);
    float k=record(pos);
    float pen=S(-.0007,.0006,pos-s)*(1.-S(.0016,.0037+fwidth(mark),abs(h-mark+.0017*paper)));
    col=mix(col,vec3(.057,.082,.054),pen*.934);
    vec2 tip=vec2(sin(x0),-cos(x0))*(1.605-k)+vec2(.0,1.633);
    vec2 arm=normalize(vec2(.348,-.41)-tip);
    vec2 r=p-tip;
    float w=dot(r,vec2(-arm.y,arm.x));
    float y=dot(r,arm);
    float width=.006+.026*S(.001,.108,y)+.0034*S(.232,.253,y);
    col*=1.-.36*bell((w-.049)/.041)*S(.023,.086,y);
    float mask=S(-.004,.003,y)*(1.-S(width-.0019,width+.001,abs(w)));
    float edge=w/width;
    vec3 metal=mix(vec3(.031,.037,.028),vec3(.207,.193,.108),.43+.27*edge+.18*wear);
    metal+=vec3(.393,.344,.157)*bell((edge+.63)/.147);
    metal*=.5+.56*S(.002,.096,y);
    metal+=vec3(.316,.259,.132)*bell((y-.124)/.006);
    metal+=vec3(.214,.197,.111)*bell((y-.145)/.004);
    col=mix(col,metal,mask);
    col=mix(col,ink,1.-S(.009,.012,length(r)));
    col*=1.-.64*grainSpots(p*26.7,.064,38.14)-.33*S(.716,.824,fb(p*67.+17.));
    return col*(.852+.157*bell(p.x/.67));
}
