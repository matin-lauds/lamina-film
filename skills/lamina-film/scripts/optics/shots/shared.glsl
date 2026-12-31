#version 430 core
// Coordinates are in frame heights. The first scanline on the GPU is also the
// first line passed to the encoder, hence +Y is down throughout this project.
in vec2 v_uv;
out vec4 output0;
uniform vec2 res;
uniform float t, u, frame, travel;
uniform int scene, passID;
uniform sampler2D noiseMap, plate;
uniform sampler3D volume;
const float PI=3.14159265359, TAU=6.28318530718;
const vec2 AR=vec2(16./9.,1.);
#define S(a,b,x) smoothstep(a,b,x)
#define sat(a) clamp(a,0.,1.)
float sq(float x){return x*x;}
float bell(float x){return exp(-x*x);}
float sd(vec2 x){return dot(x,x);}
float sd(vec3 x){return dot(x,x);}
float max3(vec3 v){return max(max(v.x,v.y),v.z);}
mat2 rot(float a) { float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float h1(float p){
    p=fract(p*.1031);p*=p+33.33;p*=p+p;return fract(p);
}
float h2(vec2 p){
    vec3 v=fract(p.xyx*vec3(.1031,.1030,.0973));v+=dot(v,v.yzx+33.33);
    return fract((v.x+v.y)*v.z);
}
vec3 h3(vec3 p){
    p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);
    return fract((p.xxy+p.yxx)*p.zyx);
}
float n2(vec2 p){
    vec2 a=fract(p);return textureLod(noiseMap,(floor(p)+a*a*(3.-2.*a)+.5)/1024.,0.).x;
}
vec2 nv2(vec2 p){
    vec2 a=fract(p);return textureLod(noiseMap,(floor(p)+a*a*(3.-2.*a)+.5)/1024.,0.).xy;
}
float n3(vec3 p){
    vec3 a=fract(p);return textureLod(volume,(floor(p)+a*a*(3.-2.*a)+.5)/128.,0.).r;
}
float fb(vec2 p){
    float f=0.,a=.54;
    for(int j=0;j<6;j++){
        f+=a*n2(p);p=mat2(1.681,1.173,-1.173,1.681)*p+17.64;
        a*=.471;
    }return f;
}
float fb3(vec3 p){
    float f=0.,a=.54;
    for(int j=0;j<5;j++){
        f+=a*n3(p);
        p=mat3(0.,1.6,1.2,-1.6,.72,-.96,-1.2,-.96,1.28)*p+8.124;
        a*=.482;
    }return f;
}
float softMin(float a,float b,float k){
    float h=sat(.5+.5*(b-a)/max(k,.000001));return mix(b,a,h)-k*h*(1.-h);
}
float ease(float p){p=sat(p);return p*p*p*(p*(6.*p-15.)+10.);}
float grainSpots(vec2 q,float rad,float seed){
    vec2 k=floor(q);vec3 rng=h3(vec3(k,seed));
    vec2 c=fract(q)-(.19+.62*rng.xy);
    return exp(-sd(c)/sq(rad*(.32+.64*rng.y)))*pow(rng.z,4.);
}
vec3 spectral(float x) {
    return .5+.5*cos(TAU*(x+vec3(0.,.33,.67)));
}
float line(float v,float w){ return 1.-S(w,w+1.1/res.y,abs(v)); }
// Camera film, one frame height per unit. Positive y points down.
vec2 arc(vec2 p,float R,vec2 center){
    vec2 q=p-center-vec2(0.,R);
    return vec2(atan(q.x,-q.y)*R,R-length(q));
}
float dust(vec2 p,float z){return fb(41.*p+z)*.69+.31*fb(169.*p+z);}
float ridges(vec2 v){
    float a=.5,f=0.;
    for(int i=0;i<6;i++){
        float q=1.-abs(n2(v)*2.-1.);
        f+=a*q*q;
        v=mat2(1.478,-1.47,1.47,1.478)*v+6.79;
        a*=.493;
    }
    return f;
}
vec3 disp(vec2 q);
void main(){
    vec2 p=(v_uv-.5)*AR;
    output0=vec4(max(disp(p),vec3(0.)),1.);
}
