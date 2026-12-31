// Shoot apex. Meristem and pairs of nested leaf primordia compressed
// together in an optical section. z is not time within the living sample.
// Successive sections reveal surfaces as they run in and out of the field.
#include "tissue.inc"
// Geometry of one folded sheath. The asymmetric turn and staggered
// azimuths are visible because this is a section through a solid.
float form(vec2 p,float z,float waist,float x0,float z0,float dx,float dz,
           float size,float lift,float curl,float twist){
    float zz=(z-z0)/dz;
    float xx=(p.x-x0)/dx;
    float r=xx+twist*zz;
    float f=zz+.16*sin(3.*xx-1.1*zz);
    float center=waist+lift*zz+.015*cos(3.1*r-zz)+curl*sq(r-.26*zz);
    float d=(p.y-center)/size;
    return (1.-sqrt(r*r+d*d+f*f))*size;
}
vec3 disp(vec2 p){
    float z=-.982+2.11*u;
    vec2 v=p;
    float w=fb3(vec3(v*5.7,z*.73)+12.71);
    float mid=fb3(vec3(v*31.2,z*2.56));
    float fine=fb(v*177.+1.52);
    float micro=fb(v*360.+6.87)-.493;
    float bg=.0034+.016*w+.011*(fine-.43);
    if(p.y<.0)return vec3(bg);
    v+=.039*(nv2(p*2.9+w*.78)-.5)+.009*(nv2(p*18.+mid*.43)-.5);
    v.y+=.017*(w-.51)+.009*(mid-.42)+.00193*micro;
    v.x+=.044*sin(z*3.72)*p.y-.016*z+.026*sin(5.12*z+6.*p.y)*S(.02,.37,p.y);
    float t=v.x-.038*sin(z*1.71);
    float edge=.071+.292*sq(t)+.018*sq(sq(t))+.011*cos(t*6.78+z)+.007*sin(t*13.-z*1.4);
    float y=v.y-edge;
    float bowl=bell((t+.07)/.66);
    float line1=.041+.041*(.53+.47*sin(t*5.1+z*2.26))+.013*sin(t*11.17-z*2.1);
    float y0=y-line1;
    vec2 m=vec2(v.x,y);
    m.y-=.014*cos(5.7*t+z)-.009*sin(13.*t-2.4*z);
    m.x+=.127*sin(z*3.11+2.7*m.y)+.075*v.y+.062*sin(8.3*y+t*3.1);
    // Two alternating orders of initiation. Their tips are separated by
    // soft negative spaces, broad at the centre and thin at the edges.
    float a=form(m,z,.205,-.338,-.601,.837,.856,.068,.008,.048,.41);
    float b=form(m,z,.164, .366, .454,.874,.873,.076,-.042,.111,-.38);
    float c=form(m,z,.319, .249,-.824,.779,.834,.082,-.043,-.050,-.38);
    float d=form(m,z,.319,-.186, .244,.737,1.137,.099,-.057,.045,.393);
    float e=form(m,z,.443, .099, .65,.591,1.02,.114,.016,.048,-.67);
    float h=form(m,z,.192,-.302,1.283,.606,.598,.076,.018,.094,.277);
    float k=form(m,z,.433,-.066,-.755,.64,.93,.115,.03,.079,.38);
    float inner=.5*(v.y-.324-.052*sin(2.11*z)-.352*sq(v.x-.28*sin(3.71*z))-.027*sin(15.*t-2.2*z));
    // A third whorl comes into view in the middle of the field.
    float i0=form(m,z,.270,.624,.065,.492,.927,.167,.068,.015,.39);
    float i1=form(m,z,.257,-.667,-.245,.513,1.227,.158,.011,.063,-.48);
    inner=max(inner,max(i0,i1));
    float AB=max(max(a,b),h);
    float CD=max(c,d);
    float main0=max(max(inner,e),k);
    float border=max(max(AB,CD),main0);
    float size0=.66+.36*n3(vec3(t*8.,y*13.1,1.+z));
    float phase=.07*cos(3.*t+z)+.062*sin(6.1*t+z);
    vec3 geometry=vec3((t+.05*cos(8.32*y+3.*t+z))*26.9,(y+.024*phase+.017*sin(7.*t+z))*37.4,z*5.97+2.17*min(z-.819,.0));
    vec3 cell=cells3(geometry+vec3(.31*w,.21*mid,.108*mid));
    float epidermis=bell((y-line1*.471)/(.46*line1));
    float morph=bell(y0/.051);
    float halo=bell(y/.031);
    float primary=bell((y-.0061)/.0088)+.56*bell((y-line1)/.0052);
    float side=.12*micro+.21*(w-.41)+.30*(mid-.48)+.20*(fine-.44);
    float interior=(.09+.48*epidermis+.067*halo+.11*morph);
    interior+=.152*primary+.057*bell((y-line1*.27)/.005);
    interior*=.893+.147*cos(t*6.1+z*2.)+.16*bowl;
    float glow=.051*bell(y/.023)+.021*bell(y/.073);
    float cellLight=.10*cell.y+.202*cell.x+.043*cell.z;
    float joins=max(max(min(a,b),min(a,h)),max(min(AB,CD),min(max(AB,CD),main0)));
    float seam=min(abs(a),min(abs(b),min(abs(c),min(abs(d),min(abs(e),min(abs(h),abs(k)))))));
    float walls=.17*bell(seam/.005)+.058*bell(seam/.026);
    float rim=.23*bell((border-.002)/.0061)+.071*bell((border-.022)/.016);
    float through=.178+.109*size0+.052*bowl+.108*mid;
    through+=rim+walls+.055*cell.y+.056*cell.z;
    through+=.012*S(-.03,.076,joins);
    through*=1.-.254*bell((seam-.016)/.0092);
    float vascular=(v.x-.038*cos(19.*v.y+5.21*t+2.*z)+.201*sin(3.8*y+z*1.4));
    float bundle=.5+.5*cos(38.*vascular+2.6*sin(6.11*v.x+z)+w*2.11);
    float womb=S(.211,.39,y)*max(.04,S(-.16,.087,inner));
    through+=womb*(.061+.141*bundle+.061*cell.y);
    through-=.095*pow(1.-bundle,4.)*S(.156,.408,y);
    through+=.121*bell((a-.04)/.044)+.095*bell((b-.048)/.047);
    through*=.968+.11*cos(12.*y+5.61*t+z*3.);
    float mat=S(-.0037,.0026,border)*S(-.009,.012,y0);
    float inside=mix(interior*.864,through,mat);
    inside+=cellLight*mix(.34+.271*epidermis,.715,mat)+side*(.24+.63*max(mat,epidermis));
    inside*=1.-.184*S(.225,.521,y);
    float edgeMask=S(-.0028,.0027,y);
    float res0=mix(bg,inside,edgeMask)+glow;
    return vec3(res0);
}
