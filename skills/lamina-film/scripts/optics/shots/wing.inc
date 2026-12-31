uniform sampler2D wings;
vec4 windowAt(vec2 q,float rear,float level){
    // Positions are in units of the leading edge. The rear plate is broader.
    vec2 uv=vec2(.017+.966*q.x,(.123+.966*q.y)*(4096./1664.));
    if(uv.x<.0||uv.x>1.||uv.y<.0||uv.y>1.)return vec4(0.);
    uv.y=(uv.y+rear)*.5;
    return textureLod(wings,uv,max(0.,level));
}
