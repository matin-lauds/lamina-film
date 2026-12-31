#!/usr/bin/env python3
"""Find candidate edit points in local audio. Requires NumPy and FFmpeg.

Time is measured from the beginning of the selected excerpt. Only observed
attacks can be beats. The tracker never extends a grid through empty space.
"""
import argparse
import json
import math
from pathlib import Path
import subprocess

import numpy as np

SR, HOP, FFT = 16000, 80, 512  # 5 ms analysis grid
DT = HOP / SR


def decode(path, start, duration):
    command = ["ffmpeg", "-nostdin", "-v", "error", "-protocol_whitelist", "file,pipe",
               "-ss", str(start), "-i", str(path.resolve()), "-map", "0:a:0"]
    if duration is not None:
        command += ["-t", str(duration)]
    command += ["-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "pipe:1"]
    data = subprocess.run(command, stdout=subprocess.PIPE, check=True).stdout
    samples = np.frombuffer(data, dtype="<f4")
    if not len(samples) or not np.isfinite(samples).all():
        raise ValueError("The selected interval contains no usable audio")
    return samples


def features(samples):
    """Positive spectral flux in five bands. Chunk the FFT for long tracks."""
    frames = np.lib.stride_tricks.sliding_window_view(
        np.pad(samples, (FFT // 2, FFT // 2 - 1)), FFT)[::HOP]
    window = np.hanning(FFT).astype("f")
    bands = [1, 6, 19, 60, 129, 257]
    out = np.zeros((len(frames), len(bands) - 1))
    previous = np.zeros((1, FFT // 2 + 1))
    for start in range(0, len(frames), 2048):
        mag = np.abs(np.fft.rfft(frames[start:start + 2048] * window))
        # Square-root compression keeps softer hits in play without making
        # very quiet bins as influential as a new bass attack.
        mag = np.sqrt(mag)
        rise = np.maximum(0, np.diff(mag, axis=0, prepend=previous))
        previous = mag[-1:]
        for n, (lo, hi) in enumerate(zip(bands, bands[1:])):
            out[start:start + len(mag), n] = rise[:, lo:hi].mean(axis=1)
    level = np.percentile(out, 98, axis=0)
    level = np.maximum(level, 0.09 * out.max(axis=0))
    scale = np.maximum(level, max(1e-7, level.max() * 0.16))
    novelty = (out / scale) @ np.array([.37, .26, .17, .12, .08])
    novelty = np.convolve(np.pad(novelty, 1), [.23, .54, .23], "valid")
    # A second view of the amplitude envelope, independent of the flux.
    power = np.square(np.pad(samples, (0, len(frames) * HOP - len(samples))))
    return novelty, power.reshape(-1, HOP).mean(axis=1, dtype=np.float64)


def peaks(x, energy):
    """Adaptive threshold plus non-maximum suppression, including the first hit."""
    candidates = np.flatnonzero((x > np.r_[-1., x[:-1]]) &
                                (x >= np.r_[x[1:], -1.]) & (x > .046 * x.max()))
    occupied = np.zeros(len(x), dtype=bool)
    hits = []
    for i in candidates[np.argsort(-x[candidates])]:
        if occupied[i]:
            continue
        area = x[max(0, i - 44):i + 45]
        mid = np.median(area)
        if x[i] < max(1.85 * mid, mid + 4.1 * np.median(abs(area - mid))):
            continue
        pre = energy[max(0, i - 9):max(0, i - 2)]
        post = energy[i:i + 8]
        if not post.size or post.max() < 1e-10:
            continue
        if pre.size and post.max() < 1.17 * pre.mean() and x[i] < 3.3 * mid:
            continue
        # Centered spectral windows see a sharp transient before its first
        # sample. Prefer the steepest nearby rise, never a generated beat.
        lo, hi = max(0, i - 1), min(len(energy), i + 4)
        delta = energy[lo:hi] - np.r_[energy[lo - 1] if lo else 0, energy[lo:hi - 1]]
        k = int(np.argmax(delta))
        tick = lo + k if delta[k] > .21 * post.max() else min(i + 1, len(x) - 1)
        hits.append((tick * DT, x[i]))
        occupied[max(0, i - 14):i + 15] = True
    if not hits:
        return np.array([]), np.array([])
    times, heights = np.array(sorted(hits)).T
    return times, heights


def chain(times, strength, hint):
    """Viterbi path over *intervals* rather than a global BPM template.

    Each state is an observed pair (i, j). Penalize sudden changes in spacing
    with a capped cost so a genuine tempo break can start a new steady run.
    """
    parents, values, periods = [], [], []
    minimum = min(.274, 54 / hint) if hint else .274
    maximum = max(1.30, 66 / hint) if hint else 1.30
    best = (0., 0, 0)
    for j, t in enumerate(times):
        indices = range(np.searchsorted(times, t - maximum),
                        np.searchsorted(times, t - minimum, "right"))
        back, scores, gaps = [], [], []
        for i in indices:
            p = t - times[i]
            weight = .24 + .38 * (strength[i] + strength[j])
            if hint:
                weight *= .64 + .76 * math.exp(-.5 * (math.log(p * hint / 60) / .115) ** 2)
            elif p < .37:
                # A stream of quiet eighth notes can dominate a slower pulse.
                weight *= .88 + .12 * min(1., weight)
            reward = (.70 * p + .155) * weight
            previous, add = -1, 0.
            if len(periods[i]):
                ratio = np.log(periods[i] / p)
                jump = np.minimum(.46, 13. * ratio ** 2)
                # Crossing a missing hit should cost less than changing metre.
                jump = np.minimum(jump, .060 + 13. * (abs(ratio) - math.log(2)) ** 2)
                gain = values[i] - jump
                candidate = int(np.argmax(gain))
                if gain[candidate] > 0:
                    previous, add = candidate, gain[candidate]
            scores.append(reward + add)
            gaps.append(p)
            back.append((i, previous))
            best = max(best, (reward + add, j, len(scores) - 1))
        parents.append(back)
        values.append(np.array(scores))
        periods.append(np.array(gaps))
    _, j, k = best
    result = [j]
    while k >= 0 and parents[j]:
        j, k = parents[j][k]
        result.append(j)
    return np.array(result[::-1])


def tempo_runs(lengths):
    """Split abrupt jumps first. Check gentler shifts across several beats."""
    transitions = np.flatnonzero(abs(np.diff(np.log(lengths))) > .149) + 1
    stack = list(reversed(np.split(np.arange(len(lengths)), transitions)))
    while stack:
        run = stack.pop()
        if len(run) >= 6:
            # A sustained change in pace can be smaller than a single
            # syncopation. Compare three intervals either side of each cut.
            spans = np.convolve(np.log(lengths[run]), np.ones(3) / 3, "valid")
            shifts = abs(spans[3:] - spans[:-3])
            j = int(np.argmax(shifts))
            if shifts[j] > .064:
                k = j + 3
                stack.extend([run[k:], run[:k]])
                continue
        yield run


def rhythm(t, heights, hint):
    if len(t) < 4:
        return [], [], 0.
    strength = np.minimum(1.05, heights / np.percentile(heights, 91))
    segments, chosen = [], set()
    gap_limit = max(1.3, 66 / hint) if hint else 1.3
    for group in np.split(np.arange(len(t)), np.flatnonzero(np.diff(t) > gap_limit) + 1):
        if len(group) < 4:
            continue
        indices = group[chain(t[group], strength[group], hint)]
        intervals = np.diff(t[indices])
        # Treat a single doubled gap between regular attacks as a rest.
        # Count it for tempo only. Never add an attack to the output list.
        steps = np.ones(len(intervals))
        for i in range(1, len(steps) - 1):
            ratios = intervals[i] / intervals[[i - 1, i + 1]]
            if np.max(abs(ratios - 2.)) <= .16:
                steps[i] = 2.
        lengths = intervals / steps
        for run in tempo_runs(lengths):
            if len(run) < 3:
                continue
            selected = indices[run[0]:run[-1] + 2]
            spacings = lengths[run]
            period = np.median(spacings)
            jitter = np.mean(abs(spacings / period - 1))
            if jitter > .078:
                continue
            chosen.update(selected.tolist())
            first, last = t[selected[0]], t[selected[-1]]
            segments.append(dict(start=round(float(first), 4), end=round(float(last), 4),
                                 bpm=round(float(60 * sum(steps[run]) / (last - first)), 2),
                                 beats=len(selected), jitter=round(float(jitter), 4)))
    if not chosen:
        return [], [], 0.
    result = sorted(chosen)
    support = sum((s["end"] - s["start"]) * (1 - 5 * s["jitter"]) for s in segments)
    # A diagnostic, not a probability. Penalize short runs and tracks on
    # which only a small portion of the observed attacks supports a pulse.
    confidence = min(1., len(result) / 8) * support / (t[-1] - t[0])
    if confidence < .45:
        return [], [], 0.
    return result, segments, round(float(np.clip(confidence, 0, 1)), 3)


def boundaries(t, power, segments, duration):
    """Local tempo discontinuities, long rests and sustained level changes."""
    options = []
    for a, b in zip(segments, segments[1:]):
        if abs(math.log(b["bpm"] / a["bpm"])) > .064 or b["start"] - a["end"] > 1.45:
            options.append((10, b["start"]))
    floor = .005 * power.mean()
    for p in t[1:]:
        i = int(round(p / DT))
        if i < 200 or i + 200 >= len(power):
            continue
        before, after = power[i-200:i].mean(), power[i:i+200].mean()
        if max(before, after) < floor:
            continue
        change = abs(math.log((after + 1e-10) / (before + 1e-10)))
        if change > 2.1:
            options.append((min(change, 8), p))
    sections = []
    for _, p in sorted(options, reverse=True):
        if 0 < p < duration and all(abs(p - q) >= 1.2 for q in sections):
            sections.append(float(p))
    return sorted(sections)


def analyze(samples, start=0., hint=None):
    duration = len(samples) / SR
    x, power = features(samples)
    t, heights = peaks(x, power)
    idx, segments, confidence = rhythm(t, heights, hint)
    accents = []
    threshold = .09 * heights.max() if len(heights) else 0.
    for i, hit in enumerate(t):
        local = heights[np.searchsorted(t, hit - 1.85):np.searchsorted(t, hit + 1.85)]
        if heights[i] >= max(threshold, .92 * np.percentile(local, 80)):
            accents.append(hit)
    beats = t[idx].tolist()
    main = max(segments, key=lambda s: s["end"] - s["start"], default=None)
    return dict(duration=duration, start=start, bpm=main["bpm"] if main else None,
                confidence=confidence, phase=round(beats[0], 4) if beats else None,
                beats=[round(b, 4) for b in beats], accents=[round(float(b), 4) for b in accents],
                sections=[round(s, 4) for s in boundaries(t, power, segments, duration)],
                transients=[round(float(b), 4) for b in t], tempo_segments=segments,
                note="Excerpt-relative seconds. Phase is the first tracked onset. Verify bar lines by ear. "
                     "BPM describes the longest stable run. Check half/double time. "
                     "Confidence is a heuristic. Sparse or irregular audio may yield no beats.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", type=Path)
    ap.add_argument("-o", "--output", required=True, type=Path)
    ap.add_argument("--start", type=float, default=0., help="seconds into the source")
    ap.add_argument("--duration", type=float, help="excerpt length in seconds")
    ap.add_argument("--bpm", type=float, help="soft tempo preference, 30 to 300")
    a = ap.parse_args()
    if a.output.exists():
        ap.error("Output exists. Choose a new path.")
    if not a.input.is_file():
        ap.error("Expected a local media file")
    if not math.isfinite(a.start) or a.start < 0:
        ap.error("--start must be finite and non-negative")
    if a.duration is not None and not (0 < a.duration < math.inf):
        ap.error("--duration must be finite and positive")
    if a.bpm is not None and not (30 <= a.bpm <= 300):
        ap.error("--bpm must be between 30 and 300")
    try:
        result = analyze(decode(a.input, a.start, a.duration), a.start, a.bpm)
        data = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)
        with a.output.open("x", encoding="utf-8") as f:
            f.write(data + "\n")
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        ap.error(str(error))


if __name__ == "__main__":
    main()
