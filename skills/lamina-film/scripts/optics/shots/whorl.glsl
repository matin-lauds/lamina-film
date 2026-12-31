// Microscope section across the scroll of an immature frond. The spiral
// is a section through a continuous sheet with an epidermis on both faces.
#include "tissue.inc"
vec3 disp(vec2 p){
    float motion=u-.37;
    float z=-.27+.57*u;
    vec2 a=p+vec2(-.014*u,.011*u);
    float fog=fb3(vec3(a*5.1,.77+.312*u));
    float pith=fb3(vec3(a*17.7+.67*fog,1.117+z*.28));
    float dither=fb(244.*p+4.611);
    float small=fb(a*77.98+.631*fog);
    float edge=.071+.295*a.x*a.x+.016*sin(7.1*a.x+.23)+.027*(fog-.427)+.009*(small-.49);
    float d=a.y-edge;
    float bg=.048+.079*fog+.16*sq(pith)+.039*(dither-.42);
    bg+=.136*bell((d+.061)/.215)*(.46+.5*fog);
    if(d<-.122)return vec3(bg)*vec3(.792,.986,1.096);
    float centre=fb(a*123.18+1.7*fog);
    vec2 q=vec2(a.x+.179,d-.232-.018*cos(5.06*a.x+1.1*z));
    q.y*=1.157;
    q.x*=.68+.13*cos(3.1*a.x+.41*z);
    q+=.029*(nv2(a*3.1+fog*.264)-.5)+.004*(nv2(a*36.1+pith)-.5);
    q+=vec2(.021*sin(5.41*a.y+2.3*z),.012*cos(12.21*a.x+2.12*z));
    float phi=atan(q.y,q.x)+.851+.87*z;
    float radius=length(q);
    float width=.15+.032*sin(4.7*radius+.51+z)+.002*pith;
    float f=radius/width-phi/TAU;
    float shell=(fract(f+.5)-.5)*width;
    float r=.054+.010*cos(phi*2.+z)+.009*sin(phi+radius*15.)+.016*(pith-.45);
    float wall=r-abs(shell);
    wall=mix(-.044,wall,S(.013,.082,radius));
    float layer=smoothstep(-.001,.007,wall);
    float cellSize=31.+4.5*sin(6.3*a.x);
    vec3 cells=cells3(vec3(q*vec2(33.,44.)+vec2(.33*pith,.45*fog),3.415+z*1.675));
    float cell=.162*cells.x+.087*cells.y+.063*cells.z;
    float surface=.119+.221*fog+.196*pith+.18*(small-.48)+.091*(dither-.49);
    float frond=surface+cell*.94+.063*bell(shell/.011);
    frond*=.687+.34*S(-.06,.048,wall);
    float side=bell((wall-.005)/.006)+.312*bell((wall-.014)/.013);
    float shadow=.113+.452*surface+.241*cell+.094*bell(wall/.018);
    shadow+=.053*bell((wall+.032)/.017)*(.48+.376*fog);
    vec3 walls=cells3(vec3(q*vec2(72.,93.)+vec2(small,1.21*pith),6.33+z*1.37));
    float ring0=bell((abs(shell)-r*.76)/.004)+.493*bell((abs(shell)-r*.58)/.0034);
    float pal=fb(vec2(56.4*a.x,9.41*d)+7.97*shell+1.117*fog);
    float halo=bell((wall-.027)/.017)*(.4+.673*centre);
    frond+=.074*ring0+.078*walls.x+.125*(pal-.46)+.051*halo;
    shadow+=.047*walls.x+.093*bell((wall+.023)/.006)*(.17+.56*pal);
    float field=mix(shadow,frond,layer)+.203*side;
    float mantle=.063+.027*cos(a.x*5.92-1.3*z)+.029*(pith-.447);
    float glass=.151+.289*bell((d-.024)/(.023+.033*fog))+.104*fog+cell*.93;
    float shade=.39*bell((d-.003)/.0051)+.142*bell((d-.016)/.005);
    field=mix(glass,field,S(mantle-.017,mantle+.004,d));
    field+=.17*bell((d-mantle-.008)/.011);
    field*=.916+.183*cos(8.*a.x+.922*a.y)+.131*(small-.488);
    float col=mix(bg,field,S(-.004,.006,d))+shade;
    col+=.091*bell(d/.023);
    col+=.057*(centre-.481)+.037*bell((d-.01)/.039)*pal;
    return vec3(col)*vec3(.794,.978,1.069);
}
