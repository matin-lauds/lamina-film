// Tracers over a curved meniscus in two fluids. The clear lower phase
// displaces the suspended grains. Only the velocity field changes.
void main(){
    int id=gl_VertexID/num;
    int i=gl_VertexID%num;
    vec3 r=random3(3*id+271),k=random3(3*id+272),q=random3(3*id+273);
    float z=r.z;
    float j=(float(i)+.5)/float(num);
    float time=u-.144*(1.-j);
    float radius=pow(r.y,1.12)*.973;
    float depth=radius;
    float speed=(.294-.12*radius+.105*k.x+.026*sin(radius*19.71+5.21*z));
    float x=(r.x-.5)*2.71-speed*time;
    float x0=x;
    float t=x+.02*cos(7.71*x+1.7*z);
    float boundary=.081+.243*x*x+.056*sq(sq(x))-.018*sin(6.1*x+.74)+.007*cos(13.*x);
    float shear=.127*bell((x+.451+.21*time)/.31)*exp(-abs(radius-.277)*3.31);
    shear+=.066*sin(5.11*x+3.12*radius+1.113*z+.2*time);
    float local=(.15+.71*depth)*shear;
    float height=boundary-.027-depth*(1.+.48*x*x)-local;
    height+=.043*bell((x-.361+.142*time)/.471)*sin(24.14*depth-3.12*x+.673*z);
    height+=.016*sin(4.1*x+3.281*z+.167*time)+.013*(k.z-.5);
    vec2 xy=vec2(x,height);
    vec2 eye=vec2(-.532-.056*time,-.121);
    vec2 rel=(xy-eye)*vec2(.78,1.01);
    xy=eye+(rot(-1.88*bell(length(rel)/.217)*(.844+.22*time))*rel)/vec2(.78,1.01);
    float q1=.464+.53*sin(21.51*r.y+2.41*z+1.07*sin(14.3*r.y));
    float group=.25+.953*q1*q1;
    float defo=.73+7.12*pow(z,2.18)+5.38*radius;
    float strength=.183+.619*pow(k.y,4.3);
    float light=(.39+.64*j)*(.18+.96*pow(k.x,2.2));
    float diameter=1.61+2.41*k.z+1.4*pow(q.z,6.);
    float alpha=group*strength*light*(.89-.37*depth);
    vec3 green=mix(vec3(.297,.726,.564),vec3(.876,.951,.871),q.x);
    show(xy,diameter,green*alpha,defo,.19);
}
