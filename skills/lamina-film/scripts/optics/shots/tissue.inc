// Optical slice through a disordered 3D pack of cells. The section cuts
// each cell at a different height. Interior intensity varies independently
// from the wall. Returned: wall, cell exposure, distance from centre.
vec3 cells3(vec3 p){
    vec3 b=floor(p),q=fract(p);
    float d0=99.,d1=99.,shade=0.;
    for(int z=-1;z<=1;z++)
    for(int y=-1;y<=1;y++)
    for(int x=-1;x<=1;x++){
        vec3 g=vec3(float(x),float(y),float(z));
        vec3 r=h3(b+g+13.41);
        vec3 a=g+.108+r*.784-q;
        float dist=dot(a,a);
        if(dist<d0){
            d1=d0;d0=dist;shade=r.y;
        }else{d1=min(d1,dist);}
    }
    float edge=.5*(sqrt(d1)-sqrt(d0));
    return vec3(exp(-sq(edge/.042)),shade,sqrt(d0));
}
