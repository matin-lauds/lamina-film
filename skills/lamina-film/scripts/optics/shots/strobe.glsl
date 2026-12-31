// A rotating sector crosses a polished shutter drum. The drum is locked to
// the gate. Only the exposed width changes, with two specular guide grooves.
// Each value is one exposure on a 25 Hz optical printer.
const float e[25]=float[](
 .083,.031,1.,.167,.02, 1.,.371,.017,1.,1., .683,.026,.385,.964,.042,
 .204,.977,.089,.024,1., .185,.033,1.,.66,.36);
const float sweep[25]=float[](
 .92,.87,-.45,.16,.94, -.69,.57,.98,-.98,-.98, .42,.84,-.34,-.18,.71,
 -.23,-.32,.32,.72,-.41, .46,.92,-.71,.31,.98);
const float gold[25]=float[](
 .12,.18,.144,.295,.08, .44,.221,.107,1.,1., .34,.11,.49,.097,.085,
 .22,.157,.17,.205,.305, .272,.162,.746,.173,.081);
vec3 disp(vec2 p){
    int j=int(clamp(floor(frame)-166.,0.,24.));
    float select=e[j];
    float wiggle=.00052*sin(float(j==9?8:j)*2.44);
    vec2 c=p-vec2(-.032+wiggle,2.066);
    float d=2.031-length(c);
    float a=atan(c.x,-c.y)*2.034;
    vec2 q=vec2(a,d);
    float emulsion=fb(p*12.+18.43)-.48;
    float fine=n2(vec2(166.,197.)*p+4.8)-.5;
    float mask=1.-S(-.0011,.0057,-d);
    float smear=.8*fb(vec2(4.*a,34.*d))+.2*fb(vec2(a*22.,441.*d));
    // A moving aperture only admits a fan of reflected light. Its edge
    // alternates sides. It never drags the whole image across the gate.
    float dir=(j==6||j==16||j==20)?-1.:1.;
    float axis=dir*(a*.89+.26*d+.06*emulsion);
    // The gate has seven visits. Only the third dwells for a second frame.
    const float travelStop[25]=float[](
        .03,.13,.651,.40,.06, .739,.375,.126,1.02,1.02, .24,.11,.173,.47,.237,
        -.102,.563,.031,.12,.689, .406,.03,.916,.031,.36);
    float pos=travelStop[j];
    float veil=1.-S(pos-.28,pos+.286,axis);
    float strength=select*(.17+.813*veil);
    vec3 clear=mix(vec3(.783,.569,.259),vec3(.991,.771,.502),1.-.842*strength);
    clear+=vec3(.080,.078,.046)*(.21+.69*fb(p*3.1+19.)+.24*(p.y+.47));
    clear+=vec3(.024,.026,.031)*emulsion+.019*fine+.045*exp(-abs(d)*8.);
    vec3 rubber=vec3(.079,.073,.066)+(.030+.054*smear)*vec3(.74,.89,1.);
    rubber+=.021*emulsion+.013*fine;
    // The edge is only a few hundredths of a frame high. No radial light rays.
    float glint=gold[j];
    // A fleeting grazing reflection resolves the grooves into a double
    // caustic only when the drum is almost closed. No global white flash.
    float lock=pow(glint,4.);
    float clean=S(.09,.34,select);
    clear=mix(clear,vec3(.98,.778,.501)+.05*emulsion+.028*fine, .78*(1.-clean));
    clear*=1.-.061*clean*veil*(1.-.92*lock);
    float s0=-.39-.24*(1.-glint);
    float hot=bell((a-s0)/.157);
    float cut=1.-S(-.062,.032,a-s0);
    float groove=d-.276-.004*emulsion;
    // Fine etched rings where the tiny aperture interrupts an interferogram.
    float zeta=length(vec2(a+.361+.064*sweep[j],d+.54));
    float grating=.5+.5*cos(154.*zeta+.93*emulsion);
    float modulation=.5+.5*cos(24.*zeta-4.7*sweep[j]);
    float lightBand=bell((d-.165)/.117)*(.27+.73*modulation);
    rubber+=vec3(.262,.16,.047)*(.48+.6*glint)*lightBand*pow(grating,2.);
    rubber+=vec3(.148,.087,.034)*bell((d-.224)/.002)*(.53+.47*cos(a*178.));
    clear+=vec3(.075,.047,.013)*lightBand*grating;
    clear*=.973+.034*bell((axis-pos)/.13);
    float lip=bell(d/.0044)+.54*bell((d-.011)/.0054);
    float shine=bell(groove/.0042)+.43*bell((groove-.016)/.0045);
    rubber+=vec3(.81,.356,.076)*(.219*lip+.29*shine);
    rubber+=vec3(.151,.079,.028)*(bell((d-.01)/.033)+.8*bell(groove/.058));
    vec3 col=mix(clear,rubber,strength*mask);
    float finger=1.-S(-.068,.033,a-s0-.39);
    float edge1=bell(d/.008)*(.59+.57*cut)+.36*bell((d-.006)/.034);
    float edge2=bell(groove/.009)*finger+.061*bell(groove/.069);
    col+=vec3(1.15,.56,.123)*glint*(edge1*(.24+.97*cut)+edge2*.74);
    col+=vec3(.772,.404,.125)*bell((a-s0+.047)/.202)*bell((d+.019)/.085)*sq(glint);
    col+=vec3(.58,.40,.19)*hot*bell(d/.036)*sq(glint);
    float node=a-s0+.042;
    float cross=bell((d+.071*node-.003)/.0092)*bell(node/.274);
    float lens=bell((d+.22*node+.012)/.054)*bell(node/.242);
    float band=bell((groove+.014*node)/.019)*bell((node-.108)/.291);
    col+=vec3(.972,.498,.128)*lock*(cross+.51*lens+1.43*band);
    col+=vec3(.389,.204,.072)*lock*bell((d+.344*node)/.095)*bell(node/.239);
    col+=vec3(.137,.062,.018)*sq(glint)*bell((a+.47)/.592)*bell((d+.036)/.29);
    col+=vec3(.098,.057,.017)*bell((axis-pos+.073)/.086)*select;
    col+=vec3(.031,.023,.009)*bell((axis-pos-.064)/.039)*select;
    col*=vec3(1.005,.972,.929);
    // End the exposure on the closed gate.
    if(j==24) col=mix(col,vec3(.216,.21,.204)+.014*emulsion,.982);
    return col;
}
