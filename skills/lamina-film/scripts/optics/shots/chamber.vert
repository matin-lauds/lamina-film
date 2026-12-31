// Bubble chamber. The emulsion records long particle arcs, opposite curls
// from a pair, and tight spirals left as the moving charges lose energy.
void main(){
    int id=gl_VertexID/num,k=gl_VertexID%num;
    float s=(float(k)+.5)/float(num);
    vec3 a=random3(id*5+124),b=random3(id*5+125),c=random3(id*5+126);
    vec3 e=random3(gl_VertexID*3+1151);
    vec3 f=random3(gl_VertexID*3+1152);
    vec2 p=vec2(0.);
    float rad=1.5+1.82*b.z;
    float gain=1.;
    float depth=.97;
    float gate=1.;
    float vel=0.;
    if(id<100){
        float x=(s-.5)*2.27;
        float dx=(b.x-.5)*.076;
        float y=.058+x*x*(.31+.047*(a.y-.5))+.096*pow(c.x,5.);
        p=vec2(x,y+(a.x-.5)*(.023+.02*abs(x))+.016*dx);
        gain=.032*pow(b.y,2.13);
        gain*=.62+.34*sin(19.1*x+b.x);
        rad=1.+3.28*b.y;
        depth=1.+13.*pow(b.x,3.);
    }else if(id<285){
        int branch=(id-100)/2;
        vec3 ray=random3(branch+1247);
        vec3 g=random3(branch+6173);
        float sign0=mod(float(id),2.)<.1?-1.:1.;
        float x=(ray.x-.5)*2.1;
        float y=.056+x*x*.331+.027*(g.z-.5);
        float R=.026+.257*pow(a.z,3.8);
        float angular=(TAU*1.9+5.8*c.x)*s;
        float shrink=exp(-(.084+.235*b.x)*angular);
        float angle=(g.x-.5)*2.31+.39*x;
        float arm=ray.y>.76?-1.:1.;
        vec2 r=rot(angle)*(vec2((1.-cos(angular)*shrink)*sign0,-sin(angular)*shrink*arm))*R;
        // Push the initial track into the emulsion before it winds down.
        r+=rot(angle)*vec2(.0,-.11*sq(ray.z)*arm)*(1.-exp(-8.*angular));
        p=vec2(x,y)+r;
        float draw=S(-.06,.04,u-.23*g.z+.07-.61*s);
        gate=draw;
        if(g.z<.21)gate=1.;
        gain=(.019+.37*pow(b.y,2.8))*sqrt(R)*shrink*(.8+.28*sign0);
        gain*=.42+2.1*pow(g.y,3.);
        depth=.5+6.*pow(g.z,4.);
        rad=1.22+2.03*a.x;
    }else{
        float x=(a.x-.5)*2.29;
        float y=.056+x*x*.331;
        float ang=-1.11+2.22*b.x;
        float r=s-.68;
        p=vec2(x,y)+rot(ang)*vec2((.11+.51*b.y)*r*r,r*(1.31+.93*a.z));
        gain=.017+.136*pow(c.y,3.81);
        rad=.85+1.73*a.y;
        depth=.8+sq(c.z)*5.;
        gain*=.25+1.61*bell((s-.68)/.26);
        if(id>384){
          p=vec2((e.x-.5)*1.93,(e.y-.5)*1.39);
          rad=1.81+5.19*pow(f.x,12.);
          gain=.12*pow(f.y,4.);
          depth=7.*f.z;
        }
    }
    float density=.24+.75*pow(e.z,3.);
    float edgeY=p.y-.059-.31*p.x*p.x;
    p.y+=.012*cos(9.4*p.x+.16)+.007*sin(15.23*p.x+.174*u)+.027*(p.x-.061)*sin(4.29*p.x-.77);
    p.y+=.019*(a.z-.5)*bell(edgeY/.116);
    p+=vec2(-.028,.007)*u+.00109*(e.xy-.5)*(1.+.76*rad);
    if(f.z<.087)p+=.011*(f.xy-.5);
    float exposure=gate*gain*6.22*density;
    show(p,rad,vec3(.951,1.,.997)*exposure,depth,.94);
}
