#!/usr/bin/env python3
"""Check a local H.264 MP4 against a frame plan and optionally draw a review sheet.

Requires Python 3.10+, NumPy, Pillow, ffmpeg and ffprobe. Output is local only.
A timestamp check cannot establish whether perceptual hits align with the music.
"""
import argparse
from fractions import Fraction
import io
import json
import math
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont


def read_plan(path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")
    fps, frames, shots = (data.get(k) for k in ("fps", "frames", "shots"))
    if any(type(n) is not int or n < 1 for n in (fps, frames)):
        raise ValueError("Expected a positive integer frame rate and frame count")
    if not isinstance(shots, list) or not shots:
        raise ValueError("Expected at least one shot")
    cursor = 0
    for i, shot in enumerate(shots, 1):
        if not isinstance(shot, dict) or any(type(shot.get(k)) is not int
                                             for k in ("start", "end", "hit")):
            raise ValueError(f"Shot {i} needs integer start, end and hit indices")
        if shot["start"] != cursor or not cursor <= shot["hit"] < shot["end"] <= frames:
            raise ValueError(f"Shot {i} must start at {cursor} with start <= hit < end")
        cursor = shot["end"]
    if cursor != frames:
        raise ValueError(f"Shots cover {cursor} frames, expected {frames}")
    return fps, frames, shots


def fast_start(path):
    """Walk top-level MP4 boxes. Compressed data can contain a false 'moov'."""
    size = path.stat().st_size
    with path.open("rb") as f:
        while f.tell() + 8 <= size:
            start = f.tell()
            length, tag = int.from_bytes(f.read(4), "big"), f.read(4)
            if length == 1:
                length = int.from_bytes(f.read(8), "big")
            elif length == 0:
                length = size - start
            if start + length < f.tell() or start + length > size:
                break
            if tag in (b"moov", b"mdat"):
                return tag == b"moov"
            f.seek(start + length)
    return None


def run(*args):
    return subprocess.check_output(args, stdin=subprocess.DEVNULL)


def verify(movie, fps, count):
    source = ["-protocol_whitelist", "file", "-i", str(movie.resolve())]
    probe = ["ffprobe", "-v", "error", "-of", "json"]
    streams = json.loads(run(*probe, "-show_streams", *source))["streams"]
    video = next((s for s in streams if s["codec_type"] == "video"), None)
    if video is None:
        raise ValueError("No video stream")
    # Decode both tracks to the end. The optional audio map admits silent films.
    run("ffmpeg", "-v", "error", "-xerror", *source, "-map", "0:v:0",
        "-map", "0:a?", "-f", "null", "-")
    frames = json.loads(run(*probe, "-select_streams", "v:0",
                            "-show_entries", "frame=pts", *source))["frames"]
    if len(frames) != count:
        raise ValueError(f"Decoded {len(frames)} frames, expected {count}")
    if any("pts" not in frame for frame in frames):
        raise ValueError("A decoded frame has no presentation timestamp")
    pts = np.array([f["pts"] for f in frames], dtype=np.int64)
    tick = float(Fraction(video["time_base"]))
    if np.any(np.diff(pts) <= 0):
        raise ValueError("Video presentation timestamps must increase strictly")
    drift = np.round(pts * tick - np.arange(count) / fps, 12)
    worst = int(np.argmax(abs(drift)))
    print(f"Decoded {count} frames at target {fps} fps, {video['width']}x{video['height']}. "
          f"Largest PTS offset {drift[worst]*1000:+.3f} ms at F{worst}.")
    tolerance = min(.5 / fps, tick / 2 + 1e-6)
    if abs(drift[worst]) > tolerance:
        raise ValueError("Frame timestamps deviate from the zero-based plan")
    expected = count / fps
    duration = float(video["duration"])
    if abs(duration - expected) > max(.001, tolerance):
        raise ValueError(f"Video duration {duration:.6f} s, expected {expected:.6f} s")
    codec = video.get("codec_name"), video.get("pix_fmt")
    tags = [video.get(key, "unknown") for key in
            ("color_primaries", "color_transfer", "color_space", "color_range")]
    order = {True: "yes", False: "no", None: "unknown"}[fast_start(movie)]
    print(f"Video {duration:.6f} s, {' '.join(str(s) for s in codec)}, fast start {order}.")
    print("Primaries / transfer / matrix / range = " + " / ".join(tags))
    if codec != ("h264", "yuv420p"):
        raise ValueError("Expected H.264 video with the yuv420p pixel format")
    if order != "yes" or tags != ["bt709", "bt709", "bt709", "tv"]:
        print("Note: check fast-start layout and Rec.709 limited-range tags for mobile delivery.")
    audio = [s for s in streams if s["codec_type"] == "audio"]
    if not audio:
        print("No audio stream. Check that a silent export was intended.")
    for s in audio:
        rate, name = int(s["sample_rate"]), s["codec_name"]
        start, length = float(s["start_time"]), float(s["duration"])
        # Allow one AAC access unit for encoder padding and 1 ms for MP4 edits.
        pad = (1024 if name == "aac" else 1) / rate + .001
        end = start + length - duration
        print(f"Audio {name}, {rate} Hz, {length:.6f} s. "
              f"Start offset {start*1000:+.2f} ms, end offset {end*1000:+.2f} ms.")
        delta = max(abs(start), abs(end), abs(length - duration))
        if delta > pad:
            raise ValueError(f"Audio offset or duration mismatch exceeds {pad*1000:.2f} ms")
        if delta > .001:
            print("Note: small container offset. Inspect the first and last audible cues.")
    print("Verify musical and visual accents by playback. Metadata alone cannot confirm sync.")
    return video


def sheet(movie, output, video, shots, fps):
    # Select real hit frames, even in one-frame shots. Keep both ends of long edits.
    indices = np.linspace(0, len(shots) - 1, min(24, len(shots))).round().astype(int)
    hits = [shots[i]["hit"] for i in indices]
    cols = min(4, len(hits)) if len(hits) <= 4 else (3 if len(hits) <= 9 else 4)
    rows = math.ceil(len(hits) / cols)
    ratio = video["width"] / video["height"]
    if video.get("sample_aspect_ratio") not in (None, "N/A", "0:1"):
        ratio *= float(Fraction(video["sample_aspect_ratio"].replace(":", "/")))
    for side in video.get("side_data_list", []):
        if int(side.get("rotation", 0)) % 180:
            ratio = 1 / ratio
    w = 440 if cols <= 2 else 352
    h = max(1, min(510, round(w / ratio)))
    w = min(w, max(1, round(h * ratio)))
    select = "+".join(f"eq(n\\,{f})" for f in hits)
    data = run("ffmpeg", "-v", "error", "-xerror", "-protocol_whitelist", "file",
               "-i", str(movie.resolve()), "-map", "0:v:0", "-an",
               "-vf", f"select={select},scale={w}:{h}:flags=lanczos,setsar=1",
               "-fps_mode", "passthrough", "-pix_fmt", "rgb24", "-f", "rawvideo", "pipe:1")
    pixels = np.frombuffer(data, dtype=np.uint8).reshape(len(hits), h, w, 3)
    margin, gap, top, row = 20, 10, 59, h + 48
    tile = max(w, 238)
    width = 2 * margin + cols * tile + (cols - 1) * gap
    im = Image.new("RGB", (width, top + rows * row + 8), "#101317")
    draw = ImageDraw.Draw(im)
    try:
        title, label, small = [ImageFont.load_default(size=s) for s in (18, 15, 13)]
    except TypeError:  # Pillow before 10.1
        title = label = small = ImageFont.load_default()
    gold, ivory, muted = "#ecbb83", "#efece5", "#b1bcc6"
    draw.text((margin, 18), "Lamina Film", font=title, fill=ivory)
    key = f"{len(hits)}/{len(shots)} shots    {fps} fps"
    draw.text((width - margin - draw.textlength(key, font=small), 23), key, font=small, fill=muted)
    draw.line((margin, 45, width - margin, 45), fill="#343940")
    for k, i in enumerate(indices):
        x, y = margin + (k % cols) * (tile + gap), top + (k // cols) * row
        im.paste(Image.fromarray(pixels[k]), (x + (tile - w) // 2, y))
        shot = shots[i]
        name = str(shot.get("scene", "")).replace("_", " ").replace("-", " ").strip()
        name = " ".join(name.split()).encode("ascii", "replace").decode()[:26]
        caption = f"{i+1:02}   {name or 'Shot'}"
        frame = f"F{hits[k]:03}   {hits[k]/fps:.2f}s"
        right = x + tile - draw.textlength(frame, font=small)
        while caption and x + draw.textlength(caption, font=label) > right - 12:
            caption = caption[:-1]
        draw.text((x, y + h + 9), caption, font=label, fill=ivory)
        draw.text((right, y + h + 10), frame, font=small, fill=gold)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=95, subsampling=0)
    with output.open("xb") as f:
        f.write(buf.getvalue())
    print(f"Wrote {output} with {len(hits)} of {len(shots)} shots.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("movie", type=Path)
    ap.add_argument("--plan", required=True, type=Path)
    ap.add_argument("-o", "--output", type=Path, help="New .jpg contact sheet, up to 24 shots")
    a = ap.parse_args()
    if not a.movie.is_file() or not a.plan.is_file():
        ap.error("Provide local video and plan files")
    if a.output and (a.output.exists() or a.output.suffix.lower() not in (".jpg", ".jpeg")):
        ap.error("Choose a new .jpg or .jpeg path")
    try:
        fps, count, shots = read_plan(a.plan)
        video = verify(a.movie, fps, count)
        if a.output:
            sheet(a.movie, a.output, video, shots, fps)
    except (OSError, ValueError, KeyError, ZeroDivisionError, subprocess.CalledProcessError) as exc:
        ap.error(f"Review failed ({exc})")


if __name__ == "__main__":
    main()
