"""Unequal exposure, focus, and mechanical motion for the optical printer.

Envelope points are relative to the first frame of each plate. Frame holds
stop only the specimen. The imaging sensor still acquires every exposure.
"""
from bisect import bisect_right

# Camera stroke as a fraction of each plate's world-space animation.
MOTION={'chamber':(.596,.618),'whorl':(.41,.567),'current':(.318,.584),
        'lamina':(.223,.448),'wingscale':(.24,.738),'reflux':(-.414,1.532),
        'reaction':(.0,1.),'capillary':(.0,1.),'passage':(.0,1.)}

def sample(d, keys):
    """Linear readings at arbitrary (also sub-frame) times, with end holds."""
    i=bisect_right(keys,(d,1.e8))
    if not i:return keys[0][1]
    if i==len(keys):return keys[-1][1]
    a,b=keys[i-1]
    c,e=keys[i]
    return b+(e-b)*(d-a)/(c-a)

def lens(name, frame, first, nominal, look):
    d=frame-first
    gain, lift, focus, fleeting=1.,0.,0.,1.
    phase=None
    if name=='apex':
        # A rack of unevenly spaced optical sections. The opening may continue
        # from the last slice before the loop. Timing is independent of type.
        q=d
        phase=sample(q,[(0,0.),(2,.020),(5,.074),(8,.098),(9,.099),(12,.145),
            (16,.167),(22,.189),(24,.192),(31,.265),(40,.336),(49,.381),
            (58,.439),(64,.468),(67,.474),(73,.497),(87,.573),(94,.618),
            (103,.669),(110,.716),(113,.731),(115,.732),(123,.788),
            (130,.841),(136,.891),(138,.895),(144,.944),(148,.964),(151,1.)])
        focus=sample(q,[(0,.76),(4,.31),(11,.08),(18,.046),(52,.17),(64,.02),
            (77,.14),(101,.0),(124,.038),(136,.004),(151,.08)])
        gain=sample(q,[(0,.78),(9,.92),(24,.98),(49,.94),(68,.89),(95,1.),(112,.94),(125,.99),(151,.98)])
        fleeting=.74
    elif name=='chamber':
        # The plate stays still. At first only light scattering is visible.
        phase=sample(d,[(0,0),(3,.031),(7,.35),(11,.736),(15,1)])
        focus=sample(d,[(0,3.58),(1,3.55),(2,3.245),(3,3.22),(4,2.878),(5,2.832),(6,2.48),(7,2.41),(8,2.109),(10,1.788),(12,1.33),(15,.702)])
        gain=1.087-.028*phase
        lift=.016
    elif name=='whorl':
        phase=sample(d,[(0,0),(1,0),(3,.29),(5,.693),(7,1),(8,1)])
        gain=1.099
        lift=.009
        fleeting=.285
    elif name=='current':
        phase=sample(d,[(0,0),(1,.122),(2,.186),(3,.317),(5,.463),(6,.506),(7,.604),(8,.671),(10,.847),(12,1.)])
        focus=.39+(.19-.39)*phase
        fleeting=.74
    elif name=='lamina':
        phase=sample(d,[(0,0),(1.5,0.),(2,.103),(3,.164),(4,.208),(5,.356),(6,.406),(7,.567),(8,.619),(9,1.),(10,1.)])
        gain=1.126+.009*sample(d,[(0,0),(8,0),(9,1)])
        focus=sample(d,[(0,.386),(1,.386),(6,.22),(8,.11),(9,-.36),(10,-.36)])
        fleeting=.21
    elif name=='venation':
        phase=sample(d,[(0,.0),(1,.013),(4,.288),(8,.62),(11,.792),(16,1.)])
        gain=sample(d,[(0,.552),(1,.584),(4,.753),(6,.854),(10,.985),(15,1.032)])
        focus=.625*(1.-phase)
    elif name=='cotyledon':
        phase=sample(d,[(0,0.),(2,.116),(5,.278),(9,.567),(12,.83),(14,1.)])
        focus=.126
        gain=1.057
    elif name=='reflux':
        phase=sample(d,[(0,0.),(2,.157),(5,.374),(8,.614),(11,.851),(13,1.)])
        gain=1.087-.143*phase
        focus=.031
    elif name=='pappus':
        phase=sample(d,[(0,0.),(3,.189),(5,.315),(8,.409),(10,.591),(12,.779),(14,1.)])
        gain=1.06
        focus=.086
    elif name=='track':
        gain=1.014
        lift=.003
        fleeting=.98
    elif name=='vernier':
        phase=sample(d,[(0,0.),(1,.024),(2,.057),(3,.202),(4,.24),(5,.438),(6,.478),
            (7,.515),(8,.701),(9,.739),(10,.878),(12,1.)])
        gain=1.
        focus=.22
    elif name=='wingscale':
        phase=sample(d,[(0,0.),(3,.196),(6,.451),(9,.653),(12,.825),(14,1.)])
        fleeting=.57
    elif name=='strobe':
        gain=sample(d,[(0,1.012),(1,1.035),(2,.995),(3,1.),(4,1.041),
            (5,.994),(6,.982),(7,1.041),(8,1.023),(9,1.023),(10,.917),(11,1.039),
            (12,1.004),(13,.952),(14,1.031),(15,1.014),(16,.953),(17,1.022),
            (18,1.04),(19,.959),(20,.994),(21,1.042),(22,1.005),(23,.96),(24,1.12)])
        fleeting=.66
    elif name=='bloom':
        phase=sample(d,[(0,.0),(1,.152),(3,.38),(6,.645),(9,.857),(11,1.)])
        gain=sample(d,[(0,.774),(1,.808),(3,.926),(7,.961),(10,.962)])
    elif name=='rings':
        phase=sample(d,[(0,.0),(2,.149),(4,.328),(7,.616),(8,.683),(13,1.)])
        gain=.912
        fleeting=.67
    elif name=='reaction':
        phase=sample(d,[(0,0.),(2,.104),(4,.31),(7,.625),(11,1.)])
    elif name=='capillary':
        phase=sample(d,[(0,0.),(2,.063),(6,.507),(9,.948),(10,1.)])
        fleeting=.30
    elif name=='passage':
        phase=sample(d,[(0,.0),(2,.181),(4,.398),(7,.715),(10,1.)])
        focus=.55*(1.-phase)
        fleeting=.36
    elif name=='echo':
        gain=1.
        fleeting=.55
    if phase is None:
        at=nominal
    else:
        a,b=MOTION.get(name,(0.,1.))
        at=a+(b-a)*phase
    opt=[look[0]+focus,*look[1:]]
    return at,opt,(gain,lift,fleeting)
