"""Local CPU renderers for Lamina Film. All coordinates use frame heights."""
import math

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from render_study import bell, cloud, flow, frost, palette, rim


SCENES = ('apex', 'chamber', 'lamina', 'current', 'bloom', 'reaction', 'vernier')
INKS = {
    'apex': ['060709', '101921', '304454', '839aa9', 'c2d1db', 'fffdfa'],
    'chamber': ['070805', '191812', '5e6157', '999d8c', 'cccdb5', 'fffef2'],
    'lamina': ['040806', '0e2113', '26412a', '537153', 'a2c497', 'fff6da'],
    'current': ['03080d', '0e2330', '355969', '7a9a9d', 'c8d7cf', 'fffaec'],
    'bloom': ['090509', '2b1618', '623225', 'ac6e53', 'dfba9a', 'fdf5de'],
    'vernier': ['090e0c', '222720', '4e5945', '879571', 'c5c7a4', 'e9e2bd'],
    'reaction': ['12070a', '3f0a11', '820e1e', 'ab202b', 'cc4f42', 'f1b485'],
}


def clip(z):
    return np.clip(z, 0., 1.)


def cells(rng):
    """Sample distorted, shared hexagonal walls in the moving section."""
    a = Image.new('L', (3264, 2112))
    draw = ImageDraw.Draw(a)
    vertices = {}
    for j in range(-1, 46):
        for i in range(-1, 70):
            center = (48*i, 48*j + 24*(i & 1))
            poly = []
            for dx, dy in [(32, 0), (16, 24), (-16, 24), (-32, 0), (-16, -24), (16, -24)]:
                p = center[0] + dx, center[1] + dy
                if p not in vertices:
                    vertices[p] = tuple(p + rng.uniform(-9., 9., 2))
                poly.append(vertices[p])
            draw.polygon(poly, int(rng.integers(15, 90)))
            draw.line(poly + [poly[0]], 250, 4)
    return np.asarray(a.filter(ImageFilter.GaussianBlur(2.1)), np.float32) / 255


def apex(x, y, texture, rng, times):
    # A plane moves through three nested pairs of folded primordia. The
    # elliptical cross sections meet, occlude each other, and split apart.
    mesh = cells(rng)
    for t in times:
        z = t*1.69 - .84
        s = x + .067*math.sin(z*2.4) + .035*texture
        d = y - (.576 + .274*s*s + .009*np.cos(12*s+3*z)) + .015*texture
        sheath = .065 + .019*np.sin(5*s + 2*z) + .013*np.cos(13*s-z)
        edge = .19 + .41*bell((d/sheath-.35)/.60) + .21*bell(d/.007)
        edge += .17*bell((d-sheath)/.006) + .11*texture
        inside = d - .318 - .039*np.sin(7*s + 4*z) - .047*texture
        seam = np.abs(inside)
        for cx, cz, cy, rise in [(-.27, -.68, .207, .073), (.38, .33, .162, .084),
                                  (.19, -.64, .292, .067), (-.25, .64, .308, .109)]:
            dz = (z-cz)/1.05
            a = (s-cx)/.85 + .25*dz
            b = (d-cy+.047*dz-.102*a*a+.024*np.cos(7*a+dz))/rise
            dist = rise*(1 - a*a - b*b - dz*dz)*.5
            np.maximum(inside, dist, out=inside)
            np.minimum(seam, np.abs(dist), out=seam)
        wall = .164*bell(seam/.005) + .083*bell(seam/.022)
        pulp = .423 + wall + .219*bell(inside/.009) + .21*texture
        pulp += .079*np.cos(46*s + 3.7*np.cos(11*d + z) - 2*z)
        keep = clip(inside*390+.5)*clip((d-sheath)*120)
        u = (s + .081*np.sin(d*8+z) + .042*z)*1240
        v = (d + .031*np.cos(s*9-z) + .027*z)*1640
        veins = mesh[np.clip(v.astype('i')+1110, 0, 2111), np.clip(u.astype('i')+1632, 0, 3263)]
        ink = edge + (pulp-edge)*keep + (.108 + .193*keep)*veins
        yield ink*clip(d*237+.5) + .067*bell(d/.029)


def lamina(x, d, texture, mist, times):
    # Rounded palisade cells. Each chloroplast moves along the same wall
    # at its own distance from the vacuole, with a different speed per cell.
    y = (d + .012*texture + .009*np.sin(9*x)) * 4.67
    row = np.floor(y)
    a = 3.48*x + .18*d + .11*np.sin(6*x+3*d) + .447*row + .072*texture
    v = 2*(y-row)-1
    u = 2*(a-np.floor(a))-1
    key = 1.507*np.floor(a) + 2.374*row
    rho = (np.abs(u)**4.3 + np.abs(v)**4.3)**(1/4.3)
    wall = .36*bell((rho-.972)/.047) + .21*bell((rho-.945)/.105)
    wall += .21*bell((rho-.879)/.021)
    film = .207 + .061*np.sin(key) + .037*mist + .139*texture
    film += .138*bell((rho-.78)/.221) + wall
    angle = np.arctan2(v, u)
    light = clip(d*220+.5)
    bg = .169 + .036*mist + .045*texture + .106*bell(d/.042)
    bg += .048*bell(np.sin(6*y + 3*x + 1.3*mist + 1.4*texture)/.63)
    base = bg*(1-light) + light*film
    for t in times:
        phase = angle + (.21+.19*np.cos(key))*t
        track = .764 + .076*np.sin(7*phase+key) + .044*np.cos(13*phase)
        dots = bell((rho-track)/.056) * bell(np.sin(9*phase+key+.4*np.sin(5*phase))/.60)
        yield base + .48*dots*light*(.71+.29*np.sin(11*phase+key))


def reaction(x, d, texture, mist, times):
    # Backtrace a pair of eddies. The first crossing time determines the
    # onset of the reaction and the age of the visible product.
    a = x + .068*texture
    b = d + .044*texture
    for cx, cy, radius, strength in [(-.22, -.139, .208, 3.83), (.16, .165, .18, -3.41)]:
        dx, dy = a-cx, b-cy
        theta = strength*bell((dx*dx+dy*dy)/(radius*radius))
        co, si = np.cos(theta), np.sin(theta)
        a, b = cx + co*dx - si*dy, cy + si*dx + co*dy
    arrival = .483 + .516*a - .237*b + .069*mist + .056*np.sin(17*b+4*a)
    fibers = .5+.5*np.sin(66*b + 8*a + .71*mist)
    ridges = bell(np.sin(43*arrival + 7*b)/.31)
    bed = .296 + .046*mist + .104*texture + .042*fibers - .121*clip(418*d)
    bed += .113*bell((d+.003)/.003)-.156*bell(d/.013)
    product = .321 + .038*fibers + .069*ridges + .115*texture
    warm = palette([(14, 8, 8), (67, 44, 33), (139, 87, 66), (227, 182, 159)])
    for t in times:
        age = t-arrival
        develop = clip(age*13 + .52)
        develop *= develop*(3-2*develop)
        yield bed + develop*(product-.122*clip(age*2.4)) + .097*bell(age/.021), warm, develop


def chamber(x, d, texture, mist, rng, times):
    """Draw fine condensation trails with different ages and lifetimes."""
    h, w = d.shape
    k = 2 if h < 800 else 1
    height = h*k
    tracks = []
    for j in range(153):
        x0 = rng.uniform(-.97,.97)
        y0 = rim(x0) + rng.normal(0,.007)
        length = rng.uniform(.17, 1.21)
        z = np.linspace(0, length, 153)
        angle = rng.uniform(-math.pi, math.pi)
        bend = rng.uniform(-2.9, 2.9)
        if j % 7 == 0:
            bend = rng.choice([-1,1])*rng.uniform(14,43)
        phi = angle + bend*z*(1+z*.77)
        a = x0 + (length/153)*np.cos(phi).cumsum() + w/(2*h)
        b = y0 + (length/153)*np.sin(phi).cumsum()
        px = list(zip(a*height, b*height))
        tracks.append((px, rng.uniform(-.63,.94), rng.uniform(.19,.95)))
    bed = .087 + .028*mist + .061*texture
    bed += .63*bell(d/.009) + .237*bell(d/.021) + .137*bell(d/.051)
    for t in times:
        plate = Image.new('L', (w*k, h*k))
        dr = ImageDraw.Draw(plate)
        for px, begin, weight in tracks:
            dt = (t-begin)
            if 0. < dt < 1.32:
                pts = px[:max(2, round(570*dt))]
                power = weight*math.exp(-dt*1.64)
                dr.line(pts, fill=int(245*power), width=max(1,round(.0027*height)))
        soft = plate.filter(ImageFilter.GaussianBlur(.0045*height))
        e = np.asarray(plate.resize((w,h)),np.float32)
        glow = np.asarray(soft.resize((w,h)),np.float32)
        trails = (.75*e + 1.79*glow)/197
        yield bed + trails*(.47+.47*bell(d/.253)+.13*texture)


def vernier(x, y, texture, mist, times):
    """An overhead chart recorder. The ink trace ends at the moving tip."""
    h, w = texture.shape
    k = 2 if h < 800 else 1
    radius = 1.698
    center = 2.249
    dx, dy = x+.053, center-y
    r = np.hypot(dx, dy)
    angle = np.arctan2(dx, dy)
    arc = radius-r
    coarse = .58*bell(arc/.0025)+.19*bell((arc-.056)/.0025)
    major = (angle * 7 + .5) % 1 - .5
    tick = (.45*bell(major/.011) + .38*bell(np.sin(major*math.tau*5)/.192))
    tick *= clip(arc*780)*clip((.032+.031*bell(major/.14)-arc)*500)
    grid = bell(np.sin(math.pi*arc/.028)/.184)+bell(np.sin(major*math.tau*5)/.169)
    paper = .667 + .047*mist + .074*texture - coarse - tick - grid*.125*clip((arc-.062)*190)
    paper -= .117*bell((arc+.203)/.141)
    a = np.linspace(-.617, .265, 624)
    reading = .174+.049*np.sin(43*a) + .026*np.cos(167*a) + .014*np.cos(268*a)
    tip = radius - reading
    path = list(zip((tip*np.sin(a)-.053+w/(2*h))*h*k, (center-tip*np.cos(a))*h*k))
    for t in times:
        n = round(390 + 76*t)
        p, q = path[n]
        tilt = .286 - .184*t
        width = h*k*.026
        sx, sy = math.sin(tilt), -math.cos(tilt)
        def pt(u, v):
            return p+width*(u*sx-v*sy), q+width*(u*sy+v*sx)
        plate = Image.new('L', (w*k, h*k))
        dr = ImageDraw.Draw(plate)
        dr.line(path[:n+1], fill=115, width=max(1,round(.0027*h*k)))
        dr.polygon([pt(0,0), pt(1.64,-1), pt(44,-1), pt(44,1), pt(1.64,1)], 144)
        dr.line([pt(1.61,-.68),pt(44,-.68)], fill=69, width=max(1,round(.0019*h*k)))
        for i in (1.62,1.91,2.06,6.27):
            dr.line([pt(i,-1),pt(i,1)], fill=94, width=max(1,round(.0021*h*k)))
        nib = plate.resize((w,h),Image.Resampling.LANCZOS)
        shadow = nib.filter(ImageFilter.GaussianBlur(.009*h))
        yield paper - np.asarray(nib,np.float32)/255 - np.roll(np.asarray(shadow,np.float32),round(.024*h),axis=1)/649


def samples(name, x, y, d, field, texture, mist, rng, times):
    if name == 'apex':
        top = int(.48*d.shape[0])
        for bottom in apex(x, y[top:], texture[top:], rng, times):
            yield np.pad(bottom, ((top, 0), (0, 0)))
    elif name == 'lamina':
        yield from lamina(x, d, texture, mist, times)
    elif name == 'reaction':
        yield from reaction(x, d, texture, mist, times)
    elif name == 'chamber':
        yield from chamber(x, d, texture, mist, rng, times)
    elif name == 'vernier':
        yield from vernier(x, y, texture, mist, times)
    else:
        h, w = d.shape
        gate = clip(d*350)
        edge = .49*bell(d/.0038) + .22*bell((d-.009)/.009) + .11*bell(d/.067)
        if name == 'current':
            for t in times:
                bottom = slice(int(.46*h), None)
                dye = flow(x, d[bottom], texture[bottom], t + .48*t*(1-t))
                image = field + .84*edge
                image[bottom] += gate[bottom]*dye*(.88 + .18*texture[bottom])
                yield image
        else:
            clock, detail = frost(1080,1920)
            bed = .21*gate*(.68 + .62*texture + .15*mist)
            bed += .104*gate*bell(np.sin(32*d + 4.7*texture + mist)/.42)
            for t in times:
                front = .084 + .415*(1 - (1 - t)**1.14)
                grains = Image.fromarray((clip((front-clock)*38)*detail).astype(np.uint8))
                small = grains.resize((w,h), Image.Resampling.BOX)
                soft = small.filter(ImageFilter.GaussianBlur(h*.006))
                walls = np.asarray(small, np.float32) + 1.26*np.asarray(soft, np.float32)
                yield field + bed + .38*edge + walls/276


def frames(name, h, times, seed):
    """Yield one H x W x 3 uint8 RGB image per normalized time in [0, 1]."""
    if name not in SCENES:
        raise ValueError(f'Unknown CPU scene {name!r}. Choose from {SCENES}.')
    w = round(h*16/9)
    rng = np.random.default_rng(seed)
    y, x = np.ogrid[:h, :w]
    x, y = (x.astype('f')+.5-w/2)/h, (y.astype('f')+.5)/h
    mist = cloud(rng,w,h,h/4)
    texture = sum(scale * cloud(rng, w, h, h/freq)
                  for scale, freq in [(.21, 8), (.11, 22), (.046, 69), (.024, 155)])
    d = y - rim(x) - .009*texture
    falloff = np.minimum(1.01, 1.052-.41*x*x-.55*(y-.55)**2)
    field = .071 + .027*mist + .079*texture
    lut = palette([tuple(bytes.fromhex(c)) for c in INKS[name]])
    values = samples(name, x, y, d, field, texture, mist, rng, map(float, times))
    for plane in values:
        if name == 'reaction':
            plane, warm, develop = plane
        grain = .017*rng.standard_normal((h,w), dtype=np.float32)
        ink = np.uint8(255*clip(falloff*plane + grain))
        image = lut[ink]
        if name == 'reaction':
            mix = develop[:,:,None]
            image = np.uint8((1.-mix)*warm[ink]+mix*image)
        yield image
