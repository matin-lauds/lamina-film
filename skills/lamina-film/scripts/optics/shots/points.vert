#version 430 core
out vec3 energy;
out float blur,edge;
uniform vec2 resolution;
uniform float u,frame;
uniform int num,N;
const float TAU=6.28318530718, PI=3.14159265;
const vec2 AR=vec2(16./9.,1.);
#define S(a,b,x) smoothstep(a,b,x)
#define sat(x) clamp(x,0.,1.)
float sq(float x){return x*x;}
float sd(vec2 x){return dot(x,x);}
float bell(float x){return exp(-x*x);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
uint mixhash(uint h){
    h=h^(h>>16u);h*=0x7feb352du;h=h^(h>>15u);h*=0x846ca68bu;h=h^(h>>16u);return h;
}
float rn(int a){return float(mixhash(uint(a)))*(1./4294967296.);}
vec3 random3(int i){return vec3(rn(i*3),rn(i*3+1),rn(i*3+2));}
void show(vec2 p,float radius,vec3 color,float foc,float rim){
    gl_Position=vec4(2.*p/AR,0.,1.);
    float r=radius*resolution.y/1080.;
    float diameter=max(1.45,sqrt(r*r+sq(foc*resolution.y/1080.)));
    energy=color*sq(r/diameter);
    gl_PointSize=diameter;
    edge=rim;
    blur=abs(foc);
}
void skip(){
    gl_Position=vec4(3.,3.,0.,1.);
    gl_PointSize=1.;energy=vec3(0.);blur=0.;edge=0.;
}
