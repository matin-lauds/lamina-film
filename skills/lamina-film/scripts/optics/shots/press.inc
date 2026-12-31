// Antialiased ink and graver lines, with line pitch in frame heights.
float ink(float d,float width){
    float f=max(.00003,min(.56*fwidth(d),1.31/res.y));
    return 1.-smoothstep(width-f,width+f,abs(d));
}
float cover(float d,float width){
    float w=max(width,.5*fwidth(d));
    return smoothstep(-w,w,d);
}
float rule(float k,float h){
    float w=max(.00025,.6*fwidth(k));
    float value=1.-smoothstep(h-w,h+w,abs(fract(k+.5)-.5));
    return value*(1.-smoothstep(.172,.41,w));
}
float wisp(vec2 p){
    return .48*n2(p*vec2(119.,.87))+.35*n2(p*vec2(478.,6.52))+.17*n2(p*132.);
}
