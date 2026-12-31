"""A silent match cut from swirling film to crystal growth.

Python 3.10+, NumPy 1.23+, Pillow 9.1+ and FFmpeg with libx264.
    python render_study.py study.mp4 --height 540
    python render_study.py timed.mp4 --plan plan.json --audio local.wav
Synthetic imagery for motion design. No specimen data or external assets.
"""
import argparse
import json
import math
from pathlib import Path
import random
import shutil
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

FPS, CUT, FRAMES = 25, 46, 100


def cloud(rng, w, h, pitch):
    """A fixed noise field, sampled at a scale relative to the picture."""
    shape = (max(2, round(h / pitch)), max(2, round(w / pitch)))
    data = rng.standard_normal(shape, dtype=np.float32)
    return np.asarray(Image.fromarray(data).resize((w, h), Image.Resampling.BICUBIC))


def palette(stops):
    p = np.linspace(0, 1, len(stops))
    return np.stack([np.interp(np.linspace(0, 1, 256), p, channel)
                     for channel in zip(*stops)], axis=1).astype(np.uint8)


def rim(x):
    return .53 + .29 * (x + .05)**2 + .018 * np.sin(6*x + .3) + .006 * np.cos(14*x)


def bell(x):
    return np.exp(-x*x)


def flow(x, d, rough, t):
    """Advect several dye bands in a pair of unequal, counter-rotating eddies."""
    a, b = x + .039*rough, d + .034*rough
    for cx, cy, radius, spin in [(-.24, .214, .215, 1.), (.28, .325, .158, -.73)]:
        dx, dy = a-cx, b-cy
        r2 = (dx*dx + dy*dy) / radius**2
        turn = spin * (3.2 + 3.6*t) / (1. + r2*r2)
        c, s = np.cos(turn), np.sin(turn)
        a, b = cx + dx*c - dy*s, cy + dx*s + dy*c
    depth = b + .045*np.sin(8*a + 3*b) + .012*np.sin(21*a + 4*b)
    depth += .0035*np.cos(50*a + 17*b)
    wave = .5 + .5*np.sin(59*depth + 2.3*np.sin(13*b))
    bands = .291 * wave**2 + .195 * (.5 + .5*np.cos(148*depth + 16*a))**4
    silk = .044*np.sin(309*depth) + .031*np.cos(252*depth + 21*a)
    return .26 + bands + silk + .119*np.cos(23*depth) + .067*np.sin(15*a+6*b)


def frost(h, w):
    """Paint a growth clock and a density map in the same specimen coordinates."""
    rand = random.Random(731).uniform
    pigment = Image.new('L', (w, h))
    birth = Image.new('F', (w, h), 9.)
    ink, when = ImageDraw.Draw(pigment), ImageDraw.Draw(birth)

    def grow(x, y, angle, size, start, n, light):
        pieces = (3, 6, 13, 23)[n]
        bend = rand(-.125, .106) / pieces
        length = size / pieces
        points = []
        for k in range(pieces + 1):
            points.append(((x + w/h/2)*h, y*h))
            if k == pieces:
                break
            angle += bend + rand(-.015, .015)
            x, y = x + length*math.cos(angle), y + length*math.sin(angle)
            if n:
                for sign in (-1, 1):
                    if rand(0, 1) < .29:
                        continue
                    side = angle + sign*rand(.91, 1.08)
                    scale = size * rand(.163, .378) * (1 - k/pieces)**.47
                    grow(x, y, side, scale, start + (k+1)*length, n-1, light*rand(.63, .87))
        for k in range(pieces):
            width = max(1, round(h * size * (.013 - .007*k/pieces)))
            pair = points[k:k+2]
            ink.line(pair, round(light * rand(.82, 1.) * (.65 if n == 3 else 1.)), width)
            when.line(pair, start + k*length, width)

    for n in range(70):
        x = rand(-.91, .91)
        grow(x, float(rim(x)), rand(0, math.tau), rand(.034, .149), rand(.0, .21), 2, 105)
    for x, tilt, size, delay in [(-.64, -.26, .199, .105), (.51, .12, .289, .126),
                                 (-.087, -.25, .421, -.018)]:
        for k in range(6):
            angle = tilt + k*math.tau/6
            grow(x, float(rim(x)), angle, size*rand(.82, 1.06), delay, 3, 194)
    return np.asarray(birth), np.asarray(pigment, np.float32)


def read_plan(path):
    """Validate the source grid and choose one boundary for this two-shot study."""
    if path is None:
        return FPS, FRAMES, CUT, [], 0.
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    if not isinstance(data, dict):
        raise ValueError('Plan must be a JSON object.')
    fps, count = data.get('fps'), data.get('frames')
    if type(fps) is not int or type(count) is not int or fps < 1 or count < 2:
        raise ValueError('Expected integer fps >= 1 and frames >= 2.')
    offset = data.get('audio_start', 0.)
    if type(offset) not in (int, float) or not math.isfinite(offset) or offset < 0:
        raise ValueError('audio_start must be a nonnegative number in seconds.')
    shots = data.get('shots')
    if not isinstance(shots, list) or not shots:
        raise ValueError('Expected one or more shots.')
    cursor, boundaries, hits = 0, [], []
    for shot in shots:
        if not isinstance(shot, dict) or any(type(shot.get(k)) is not int
                                             for k in ('start', 'end', 'hit')):
            raise ValueError('Each shot needs integer start, end and hit frames.')
        if shot['start'] != cursor or not cursor <= shot['hit'] < shot['end'] <= count:
            raise ValueError('Shots must be contiguous with start <= hit < end.')
        cursor = shot['end']
        hits.append(shot['hit'])
        if cursor < count:
            boundaries.append(cursor)
    if cursor != count:
        raise ValueError('Shots must cover the full frame count.')
    cut = min(boundaries, key=lambda f: abs(100*f - 46*count),
              default=(46*count + 50)//100)
    return fps, count, cut, hits, offset


def progress(start, end, hits):
    """Pin mid-action to the closest interior hit. Emit exactly end-start samples."""
    if end - start == 1:
        return np.array([.5])
    lo, hi = start, end-1
    anchor = min((i for i in hits if lo < i < hi),
                 key=lambda i: abs(2*i-lo-hi), default=None)
    if anchor is None:
        return np.linspace(0., 1., end - start)
    return np.interp(np.arange(start, end), [lo, anchor, hi], [0., .5, 1.])


def frames(h, count=FRAMES, cut=CUT, hits=()):
    w = round(h * 16 / 9)
    rng = np.random.default_rng(372)
    y, x = np.ogrid[:h, :w]
    x, y = (x.astype('f')+.5-w/2)/h, (y.astype('f')+.5)/h
    base = cloud(rng, w, h, h/4)
    texture = sum(scale * cloud(rng, w, h, h/freq)
                  for scale, freq in [(.21, 8), (.11, 22), (.046, 69), (.024, 155)])
    # Let surface imperfections follow the same contour on both sides of the cut.
    d = y - rim(x) - .007*texture
    edge = .49*bell(d/.0038) + .22*bell((d-.009)/.009) + .11*bell(d/.067)
    gate = np.clip(d*350, 0, 1)
    falloff = np.clip(1.06 - .39*x*x - .49*(y-.55)**2, .36, 1.)
    field = .071 + .027*base + .079*texture
    cool = palette([(4, 7, 12), (12, 30, 43), (58, 96, 111),
                    (136, 171, 172), (209, 218, 204), (254, 249, 235)])
    warm = palette([(9, 5, 9), (43, 22, 24), (98, 50, 37),
                    (172, 110, 83), (223, 186, 154), (253, 245, 222)])

    times = np.concatenate((progress(0, cut, hits), progress(cut, count, hits)))
    for f, phase in enumerate(times):
        t = float(phase)
        if f < cut:
            time = t + .48*t*(1.-t)
            dye = flow(x, d, texture, time)
            exposure = field + gate*dye*(.88 + .18*texture) + .84*edge
            colors = cool
        else:
            if f == cut:
                clock, detail = frost(1080, 1920)
                bed = .21*gate*(.68 + .62*texture + .15*base)
                bed += .104*gate*bell(np.sin(32*d + 4.7*texture + base)/.42)
            front = .084 + .415*(1. - (1. - t)**1.14)
            visible = np.clip((front-clock)*38, 0, 1)
            grains = Image.fromarray((visible*detail).astype(np.uint8))
            small = grains.resize((w, h), Image.Resampling.BOX)
            soft = small.filter(ImageFilter.GaussianBlur(h*.006))
            detail_film = np.asarray(small, np.float32) + 1.26*np.asarray(soft, np.float32)
            exposure = field + bed + .38*edge + detail_film/276
            colors = warm
        grain = .016*rng.standard_normal((h, w), dtype=np.float32)
        density = (exposure*falloff + grain)*255
        yield colors[np.clip(density, 0, 255).astype(np.uint8)]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output', type=Path)
    p.add_argument('--height', type=int, choices=(540, 1080), default=540)
    p.add_argument('--plan', type=Path, help='Local JSON plan, at least two frames')
    p.add_argument('--audio', type=Path, help='Local audio file, requires --plan')
    args = p.parse_args()
    try:
        fps, count, cut, hits, offset = read_plan(args.plan)
    except (OSError, ValueError, OverflowError) as error:
        p.error(str(error))
    if args.audio and (not args.plan or not args.audio.is_file()):
        p.error('--audio requires a plan and a local audio file.')
    out, h = args.output, args.height
    if out.suffix.lower() != '.mp4' or out.exists():
        p.error('Choose a new .mp4 path. Existing files will not be replaced.')
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as folder:
        tmp = Path(folder) / 'render.mp4'
        cmd = ['ffmpeg', '-v', 'error', '-n', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
               '-s', f'{round(h*16/9)}x{h}', '-r', str(fps), '-i', 'pipe:0']
        if args.audio:
            samples = max(1, (count*48000 + fps//2)//fps)
            cmd += ['-protocol_whitelist', 'file', '-ss', f'{offset:.9f}',
                    '-i', str(args.audio.resolve()), '-map', '0:v:0', '-map', '1:a:0',
                    '-af', f'asetpts=PTS-STARTPTS,aresample=48000,apad,atrim=end_sample={samples}',
                    '-c:a', 'aac', '-b:a', '192k', '-movie_timescale', '48000']
        else:
            cmd += ['-an']
        cmd += ['-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
               '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-colorspace', 'bt709',
               '-color_primaries', 'bt709', '-color_trc', 'bt709', '-bsf:v', 'h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0',
               '-movflags', '+faststart+write_colr', str(tmp.resolve())]
        try:
            with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
                for image in frames(h, count, cut, hits):
                    proc.stdin.write(image.tobytes())
        except BrokenPipeError:
            raise SystemExit('FFmpeg closed its input. See its error above.') from None
        if proc.returncode:
            raise SystemExit(f'FFmpeg exited with {proc.returncode}')
        with tmp.open('rb') as src, out.open('xb') as dest:
            shutil.copyfileobj(src, dest)
    print(f'{out} | {count} frames at {fps} fps | cut at frame {cut}')


if __name__ == '__main__':
    main()
