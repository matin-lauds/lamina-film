#!/usr/bin/env python3
"""Lamina Film. Render an original silent or audio-led short from named scenes."""
import argparse
import json
import math
from pathlib import Path
import subprocess

import numpy as np
import analyze_beats
import portable
import score
import finish


def engine(mode, height, seed):
    if mode == "cpu":
        return None
    try:
        import cv2
        import scipy.spatial
        from optics.render import Film
        return Film(round(height*16/9), height, seed)
    except Exception as e:
        if mode == "gl":
            raise RuntimeError(f"OpenGL 4.3 renderer unavailable: {e}") from e
        print(f"Using the portable CPU renderer. OpenGL initialization returned {e}.")
        return None


def clock(args, cpu):
    if args.plan:
        if any([args.scenes, args.title, args.cuts, args.cues, args.start, args.bpm,
                args.duration, args.fps, args.pace]):
            raise ValueError("A saved plan owns cuts, titles, fps and source offset. Edit the JSON instead.")
        return score.check(json.loads(args.plan.read_text("utf-8-sig")))
    if args.cues:
        if args.start or args.bpm or args.duration:
            raise ValueError("Set duration and source offset inside the cue file")
        data = json.loads(args.cues.read_text("utf-8-sig"))
    elif args.audio:
        samples = analyze_beats.decode(args.audio, args.start, args.duration)
        data = analyze_beats.analyze(samples, args.start, args.bpm)
        if args.duration and args.duration-data["duration"] > .05:
            print(f"Track ended early. Using {data['duration']:.3f} seconds of available audio.")
        if not data["beats"]:
            print("No stable pulse found. Using reliable attacks and editorial spacing.")
        else:
            print(f"{len(data['beats'])} measured beats. Longest run {data['bpm']} BPM.")
    else:
        if args.bpm or args.start:
            raise ValueError("--start and --bpm require --audio. Use --cuts for a manual edit.")
        data = {"duration": args.duration if args.duration else 12.}
    scenes = [s.strip() for s in args.scenes.split(",")] if args.scenes else None
    cuts = [float(t) for t in args.cuts.split(",")] if args.cuts else None
    return score.compose(data, fps=args.fps or 25, pace=args.pace or "measured",
                         scenes=scenes, titles=args.title or [], cuts=cuts, cpu=cpu)


def prepare(plan):
    """Carry a single microtome pass through successive cards and around the loop."""
    shots = plan["shots"]
    last = len(shots)
    while last and shots[last-1].get("lines") and shots[last-1]["scene"] == "apex":
        last -= 1
    if last < len(shots):
        join = last > 0 and shots[0]["scene"]=="apex" and not shots[0].get("lines")
        stop = .78 if join else 1.
        first = shots[last]["start"]
        duration = plan["frames"]-first
        if join:
            shots[0].setdefault("phase",[stop, .892, 1.])
        for shot in shots[last:]:
            shot.setdefault("phase", [round(stop*(shot[key]-first)/duration, 7)
                                      for key in ("start","hit","end")])
    for shot in shots:
        if shot["scene"]=="strobe":
            # A contact is a closure, with an open exposure between closures.
            a,b = shot["start"], shot["end"]
            if "contacts" in shot:
                hits = shot["contacts"]
                if (not hits or any(type(f) is not int or not a<=f<b for f in hits)
                        or any(j-i<2 for i,j in zip(hits,hits[1:]))):
                    raise ValueError("Separate shutter contacts by at least two frames inside their shot")
            elif plan.get("accents") or plan.get("beats"):
                hits = []
                for f in sorted({*plan.get("beats",[]), *plan.get("accents",[])}):
                    if a<=f<b and (not hits or f-hits[-1]>=max(2,round(.1*plan["fps"]))):
                        hits.append(f)
                shot["contacts"] = hits or [shot["hit"]]
            if shot.get("contacts"):
                shot["hit"] = min(shot["contacts"], key=lambda x: abs(x-shot["hit"]))
        default = [0., .345 if shot["scene"]=="strobe" else .5, 1.]
        phase = shot.setdefault("phase",default)
        if len(phase)!=3 or any(not 0 <= p <= 1 for p in phase):
            raise ValueError("phase needs three normalized poses in [0,1]")
    return plan


def poses(shot):
    if shot.get("contacts") and shot["scene"]=="strobe":
        close = [2,5,8,13,16,19,22]
        dwell = [1,4,7,11,14,17,21]
        poses = []
        n = 0
        for f in range(shot["start"],shot["end"]):
            if f in shot["contacts"]:
                k = close[n%len(close)]
                n += 1
            else:
                k = dwell[n%len(dwell)]
            poses.append((k+.5)/25)
        return poses
    a,m,b = shot["phase"]
    return np.interp(list(score.phases(shot)), [0,.5,1], [a,m,b]).tolist()


def events_for(plan):
    if "effects" in plan:
        entries = plan["effects"]
        if not isinstance(entries, list):
            raise ValueError("effects must be a list of absolute frame numbers")
        if any(type(f) is not int or not 0 <= f < plan["frames"] for f in entries):
            raise ValueError("An effect frame is outside the film")
        if entries != sorted(set(entries)):
            raise ValueError("Use distinct effect frames in increasing order")
        return [(f,.72) for f in entries]
    cues = []
    for shot in plan["shots"]:
        scene = shot["scene"]
        if scene=="strobe":
            previous = -1
            for i, phase in enumerate(poses(shot)):
                k = min(24,int(25*phase))
                if k in (2,5,8,13,16,19,22) and k != previous:
                    cues.append((shot["start"]+i,.94))
                previous = k
        elif scene in ("echo","track","vernier","bloom"):
            cues.append((shot["hit"],.53))
        elif shot.get("lines") or shot["start"]==0:
            cues.append((shot["start"],.34))
    return cues


def picture(plan, gpu, args):
    for i, shot in enumerate(plan["shots"]):
        name, start = shot["scene"], shot["start"]
        print(f"F{start:04d}  {name:12}  hit F{shot['hit']:04d}",flush=True)
        times = poses(shot)
        if gpu:
            source = (gpu.frame(name,p,start+j) for j,p in enumerate(times))
        else:
            seed = args.seed if name=="apex" else args.seed+i
            source = portable.frames(name,args.height,times,seed)
        ink = finish.lettering(shot["lines"],args.height,args.font) if shot.get("lines") else []
        for j, rgb in enumerate(source):
            yield finish.title(rgb,ink,j,len(times),plan["fps"]) if ink else rgb


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("-o","--output",type=Path,required=True,help="New MP4, or new JSON with --plan-only")
    ap.add_argument("--plan-only",action="store_true",help="Write the proposed edit without rendering")
    ap.add_argument("--plan",type=Path,help="Render a reviewed JSON plan instead of planning again")
    ap.add_argument("--engine",choices=["auto","cpu","gl"],default="auto")
    ap.add_argument("--height",type=int,choices=[288,360,540,720,1080],default=1080)
    ap.add_argument("--fps",type=int,choices=range(1,121),metavar="FPS")
    ap.add_argument("--duration",type=float,help="Seconds, default 12 without audio or the available audio excerpt")
    ap.add_argument("--audio",type=Path,help="Local audio or video file")
    ap.add_argument("--rhythm-only",action="store_true",help="Time to the audio without including its sound")
    ap.add_argument("--sfx",action="store_true",help="Synthesize sparse contacts on key actions")
    ap.add_argument("--effects-at",help="Override automatic contacts with comma-separated global frames. Implies --sfx")
    ap.add_argument("--start",type=float,default=0.,help="Offset in the input audio, in seconds")
    ap.add_argument("--bpm",type=float,help="Soft tempo hint for audio analysis")
    ap.add_argument("--cues",type=Path,help="Excerpt-relative beat analysis JSON, manual or detected")
    ap.add_argument("--pace",choices=["linger","measured","brisk"])
    ap.add_argument("--scenes",help="Comma-separated plate names before the titles, in order")
    ap.add_argument("--cuts",help="Exact internal cut seconds, including entry to each title card")
    ap.add_argument("--title",action="append",help="One card. Separate two lines with |. Repeat for another card.")
    ap.add_argument("--font",type=Path,help="Optional local title font with the needed glyphs")
    ap.add_argument("--seed",type=int,default=86341,help="Nonnegative procedural texture seed")
    args = ap.parse_args()
    target = args.output
    if args.plan_only and args.plan:
        ap.error("Choose --plan-only or --plan")
    if target.suffix.lower()!=(".json" if args.plan_only else ".mp4"):
        ap.error("Expected a .json plan or .mp4 movie")
    sidecar = target.with_suffix(".json")
    if target.exists() or (not args.plan and sidecar.exists()):
        ap.error("Choose a new output name. Existing movies and plans are preserved.")
    if args.audio and not args.audio.is_file():
        ap.error("Audio must be a local file")
    if args.rhythm_only and not args.audio:
        ap.error("--rhythm-only requires --audio")
    if args.duration is not None and not 0 < args.duration < math.inf:
        ap.error("--duration must be positive and finite")
    if args.seed<0 or not 0<=args.start<math.inf or (args.bpm is not None and not 30<=args.bpm<=300):
        ap.error("Check the seed, offset and tempo (30 to 300 BPM)")
    try:
        gpu = engine(args.engine,args.height,args.seed) if not args.plan_only else None
        cpu = args.engine=="cpu" or (not args.plan_only and gpu is None)
        plan = prepare(clock(args,cpu))
        if args.effects_at is not None:
            plan["effects"] = [int(f) for f in args.effects_at.split(",")]
        if "effects" in plan:
            events_for(plan)
        names = {s["scene"] for s in plan["shots"]}
        if cpu and not names.issubset(portable.SCENES):
            raise ValueError(f"These plates require OpenGL: {sorted(names-set(portable.SCENES))}. "
                             f"CPU choices: {', '.join(portable.SCENES)}")
        if "strobe" in names:
            print("FLASH WARNING: the strobe plate contains rapid changes of brightness.")
        target.parent.mkdir(parents=True,exist_ok=True)
        if not args.plan:
            with sidecar.open("x",encoding="utf-8") as f:
                json.dump(plan,f,ensure_ascii=False,indent=2,allow_nan=False)
                f.write("\n")
            print(f"Edit plan saved to {sidecar}")
        if args.plan_only:
            return
        sfx = events_for(plan) if args.sfx or args.effects_at is not None else None
        audio = None if args.rhythm_only else args.audio
        finish.encode(target,picture(plan,gpu,args),plan,args.height,audio,sfx,args.seed)
        print(f"Rendered {target} | {plan['frames']} frames at {plan['fps']} fps")
    except (ValueError,KeyError,IndexError,TypeError,OSError,RuntimeError,OverflowError,AttributeError,
            subprocess.CalledProcessError,ImportError) as e:
        ap.error(str(e))


if __name__=="__main__":
    main()
