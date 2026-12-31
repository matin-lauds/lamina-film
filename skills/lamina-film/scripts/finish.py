"""Shared type, sound effects and delivery for both renderers."""
from pathlib import Path
import math
import subprocess
import tempfile
import shutil
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SERIF = Path(__file__).parent/"fonts"/"Newsreader.ttf"


def ease(x):
    x = max(0., min(x, 1.))
    return x*x*(3-2*x)


def lettering(lines, h, font_path):
    """Register the visible ink at optical centers. Never stretch the face."""
    w, factor = round(h*16/9), 3
    font = ImageFont.truetype(str(font_path or SERIF), round(.097*h*factor))
    if not font_path:
        font.set_variation_by_axes([470, 31])
    layers = []
    if any(len(line) > 160 for line in lines):
        raise ValueError("Break very long titles into cards before rendering")
    for row, text in enumerate(lines):
        box = font.getbbox(text)
        mask = Image.new("L", (box[2]-box[0]+6, box[3]-box[1]+6))
        ImageDraw.Draw(mask).text((3-box[0], 3-box[1]), text, font=font, fill=255)
        layers.append(mask.crop(mask.getbbox()))
    scale = min(1/factor, .77*w/max(m.width for m in layers), .079*h/max(m.height for m in layers))
    if scale*factor < .47:
        print("Long title. Inspect type size on a phone or edit the line breaks.")
    inks = []
    for row, mask in enumerate(layers):
        x, y = ((.5, .445) if len(lines)==1 else [(.453, .407), (.562, .493)][row])
        ink = mask.resize((max(1,round(mask.width*scale)), max(1,round(mask.height*scale))),
                          Image.Resampling.LANCZOS)
        inks.append((ink, int(x*w-ink.width/2), int(y*h-ink.height/2)))
    return inks


def title(rgb, layers, f, length, fps):
    canvas = Image.fromarray(rgb)
    h = canvas.height
    fade_in = max(1, min(.23*fps, .21*length))
    fade_out = max(1, min(.56*fps, .31*length))
    for j,(ink, x, y) in enumerate(layers):
        delay = min(.073*fps, .047*length)*j
        arrive = ease((f+.21-delay)/fade_in)
        leave = ease((length-1-f-delay*1.3)/fade_out)
        a = arrive*leave
        if a < .002:
            continue
        mask = ink
        if a < .999:
            mask = mask.filter(ImageFilter.GaussianBlur(.0029*h*(1-a)))
            mask = mask.point(lambda z: int(z*a+.5))
        y += round(h*(.005*(1-arrive)-.003*(1-leave)))
        canvas.paste((252,249,242), (x,y,x+ink.width,y+ink.height), mask)
    return np.asarray(canvas)


def sounds(plan, events, target, seed):
    """Short aperiodic contacts and paired mechanical stops, no melodic bed."""
    sr = 48000
    total = round(sr*plan["frames"]/plan["fps"])
    rng = np.random.default_rng(seed)
    buf = np.zeros(total, dtype="f")
    for frame, weight in events:
        index = round(sr*frame/plan["fps"])
        t = np.arange(min(total-index, round(sr*.145)))/sr
        for offset, strength, decay in [(0,1,.008),(.021,.36,.013)]:
            dt = np.maximum(t-offset, 0)
            env = (1-np.exp(-dt/.00036))*np.exp(-dt/decay)
            noise = rng.normal(size=len(t))
            click = np.convolve(noise, [.24,.33,.27,.16], mode="same")[:len(t)]
            body = np.sin(math.tau*(196*dt + 3.2*(1-np.exp(-dt*83))))
            buf[index:index+len(t)] += weight*strength*env*(.34*click+.16*body)
    with wave.open(str(target),"wb") as out:
        out.setparams((1,2,sr,0,"NONE","not compressed"))
        out.writeframes(np.int16(np.clip(buf,-.85,.85)*32767).astype("<i2").tobytes())


def encode(path, images, plan, h, audio, effects, seed):
    """Pipe RGB frames and explicitly map only the chosen audio streams."""
    fps, count = plan["fps"], plan["frames"]
    w = round(h*16/9)
    with tempfile.TemporaryDirectory(dir=path.parent) as wd:
        out = Path(wd)/"film.mp4"
        cmd = ["ffmpeg","-loglevel","error","-nostdin","-n","-f","rawvideo",
               "-pix_fmt","rgb24","-s",f"{w}x{h}","-framerate",str(fps),"-i","pipe:0"]
        if audio:
            cmd += ["-protocol_whitelist","file","-ss",str(plan.get("audio_start",0)),
                    "-i",str(audio.resolve())]
        if effects is not None:
            foley = Path(wd)/"effects.wav"
            sounds(plan, effects, foley, seed)
            cmd += ["-i", str(foley)]
        cmd += ["-map","0:v"]
        if audio or effects is not None:
            trim = f"asetpts=PTS-STARTPTS,aresample=48000,apad,atrim=end_sample={round(48000*count/fps)}"
            if audio and effects is not None:
                cmd += ["-filter_complex", f"[1:a:0]{trim},volume=0.76[bed];"
                        "[bed][2:a:0]amix=inputs=2:duration=first:normalize=0:weights='1 0.31'[mix]",
                        "-map","[mix]"]
            else:
                cmd += ["-map","1:a:0","-af",trim]
            cmd += ["-ac","2","-c:a","aac","-ar","48000","-b:a","256k","-movie_timescale","48000"]
        else:
            cmd += ["-an"]
        cmd += ["-map_metadata","-1","-map_chapters","-1",
                "-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1",
                "-color_range","tv","-colorspace","bt709","-color_primaries","bt709",
                "-color_trc","bt709","-c:v","libx264","-preset","fast","-crf","16",
                "-bsf:v", "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0",
               "-movflags","+faststart+write_colr",str(out)]
        n = 0
        with subprocess.Popen(cmd, stdin=subprocess.PIPE) as encoder:
            for image in images:
                if image.shape != (h,w,3) or image.dtype != np.uint8:
                    raise ValueError(f"Bad RGB frame {n}")
                encoder.stdin.write(image.tobytes())
                n += 1
        if n != count or encoder.returncode:
            raise RuntimeError(f"Encoded {n}/{count} frames, ffmpeg status {encoder.returncode}")
        with out.open("rb") as src, path.open("xb") as dst:
            shutil.copyfileobj(src,dst)
