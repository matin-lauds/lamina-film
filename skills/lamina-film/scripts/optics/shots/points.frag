#version 430 core
in vec3 energy;
in float blur,edge;
out vec4 result;
void main(){
    vec2 q=gl_PointCoord-.5;
    float r=4.*dot(q,q);
    if (r>1.)discard;
    float f=exp(-r*3.2)-.04076;
    f=mix(f,.39*(1.-smoothstep(.7,1.,r))+.31*exp(-((r-.76)/.125)*((r-.76)/.125)),edge*smoothstep(2.,8.,blur));
    result=vec4(energy*f,1.);
}
