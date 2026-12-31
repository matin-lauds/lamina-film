"""Map a soundtrack or an editorial clock to integer frame intervals."""
from bisect import bisect_left
from math import floor, isfinite
from statistics import median

# Available plates are a vocabulary. These are starter montages, not a fixed EDL.
GPU = ("apex chamber venation cotyledon reflux pappus track whorl current vernier "
       "lamina wingscale strobe bloom rings reaction capillary passage echo").split()
ORDER = ("apex chamber venation cotyledon reflux pappus track whorl current vernier "
         "lamina wingscale bloom rings reaction capillary passage echo").split()
SHORT = "apex current lamina chamber vernier bloom reaction".split()


def nearest(seconds, rate):
    return floor(seconds*rate + .5)


def check(plan):
    n, fps = plan["frames"], plan["fps"]
    if type(n) is not int or n < 2 or type(fps) is not int or not 1 <= fps <= 120:
        raise ValueError("Expected at least two frames and an integer fps in 1..120")
    off = plan.get("audio_start", 0.)
    if not isfinite(off) or off < 0:
        raise ValueError("Invalid source offset")
    at = 0
    for shot in plan["shots"]:
        a, b, h = (shot[k] for k in ("start", "end", "hit"))
        if any(type(x) is not int for x in (a, b, h)) or not (at == a <= h < b <= n):
            raise ValueError(f"Invalid interval or hit near frame {at}")
        if shot["scene"] not in GPU:
            raise ValueError(f"Unknown plate {shot['scene']!r}. Choose from {', '.join(GPU)}")
        rows = shot.get("lines", [])
        if not isinstance(rows, list) or len(rows) > 2 or any(
                not isinstance(r, str) or not r.strip() for r in rows):
            raise ValueError("Each title needs one or two nonempty lines")
        at = b
    if at != n:
        raise ValueError("Shots must cover [0, frames)")
    return plan


def choose(cues, target, lo, hi, window):
    """Select a nearby cue. A section change can displace a weaker beat."""
    if lo > hi:
        raise ValueError("Not enough frames for all shots")
    target = min(hi, max(lo, target))
    best = (float("inf"), target)
    for group, bias in cues:
        i = bisect_left(group, target)
        for f in group[max(0, i-1):i+1]:
            if lo <= f <= hi and abs(f-target) <= window:
                best = min(best, (abs(f-target)-bias*window, f))
    return best[1]


def compose(data, fps=25, pace="measured", scenes=None, titles=(), cuts=None, cpu=False):
    """All seconds are excerpt-relative. Never accumulate rounded beat intervals."""
    duration = data["duration"]
    if not isfinite(duration) or duration <= 0 or not 1 <= fps <= 120:
        raise ValueError("Use a positive duration and fps in 1..120")
    end = nearest(duration, fps)
    if end < 2:
        raise ValueError("Excerpt is too short")
    def events(key):
        return sorted({nearest(x, fps) for x in data.get(key, [])
                       if isfinite(x) and 0 <= x < duration and nearest(x, fps) < end})
    beats = events("beats") if data.get("confidence", 1.) >= .45 else []
    accents = events("accents")
    sections = events("sections")
    cues = [(sections, .68), (accents, .26), (beats, 0.)]
    clock = {"linger": 1.53, "measured": .94, "brisk": .61}[pace]
    if len(beats) >= 4:
        period = median(b-a for a, b in zip(beats, beats[1:]))/fps
        # Adapt density to the local pulse without treating every beat as a cut.
        clock = .38*clock + .62*period*max(1, nearest(clock/period, 1))
        clock = min(2.1, max(.42, clock))
    cards = [t.split("|") for t in titles]
    if cuts is not None:
        marks = [0] + [nearest(t, fps) for t in cuts] + [end]
        if any(a >= b for a, b in zip(marks, marks[1:])):
            raise ValueError("Cuts must be internal, strictly increasing and on distinct frames")
        count = len(marks)-1-len(cards)
        if count < 0 or (scenes and count != len(scenes)):
            raise ValueError("Supply exactly one fewer cut than the total of scenes and title cards")
    else:
        hold = [max(1.85, min(4.5, 1.18+len(' '.join(lines))*.062)) for lines in cards]
        if cards and duration < len(cards)*1.05+.24:
            raise ValueError("Title cards need more reading time. Extend the film or remove a card.")
        # Plan the reading time first. Keep the rhythm alive under the lettering.
        scale = min(1., max(.0, duration-.45) / max(sum(hold), .001))
        hold = [max(1., h*scale) for h in hold]
        body = nearest(duration-sum(hold), fps)
        count = len(scenes) if scenes else max(1, nearest(body/fps/clock, 1))
        if not scenes:
            # Give the limited CPU repertoire longer holds before recycling it.
            count = min(count, max(len(SHORT if cpu else ORDER), round(body/fps/2.4)))
        if body < count*2 or (count>1 and body < count*nearest(.12, fps)):
            raise ValueError("Too many scenes or title cards for this excerpt")
        # Start and end with more air. Nonuniform weights remain useful without music.
        weights = [(.88, 1.14, .75, 1.31, .66, .83, 1.17)[i % 7] for i in range(count)]
        weights[0] *= 1.39
        weights[-1] *= 1.15
        if scenes:
            for i, name in enumerate(scenes):
                if name in ("strobe", "vernier", "track", "echo"):
                    weights[i] = max(1.25, weights[i])
        ideals, accum = [0], 0.
        for w in weights:
            accum += w
            ideals.append(nearest(accum / sum(weights), body))
        for h in hold:
            ideals.append(ideals[-1]+nearest(h, fps))
        ideals[-1] = end
        marks = [0]
        for i, t in enumerate(ideals[1:-1], 1):
            prev, nxt = ideals[i-1], ideals[i+1]
            # Never steal more than 42 percent of either neighbour.
            left, right = int(.42*(t-prev)), int(.42*(nxt-t))
            if i >= count:
                left, right = min(left, round(.27*fps)), min(right, round(.27*fps))
            low, high = max(marks[-1]+1, t-left), t+right
            # Keep a single strong attack from leaving a tiny adjacent exposure.
            if i < count:
                low = max(low, marks[-1]+int(.61*(t-prev)))
            f = choose(cues, t, min(t, low), high, max(left, right))
            marks.append(f)
        marks.append(end)
    if not scenes:
        pool = SHORT if cpu else ORDER
        if count <= len(pool):
            scenes = [pool[round(i*(len(pool)-1)/max(count-1, 1))] for i in range(count)]
        else:
            scenes = [pool[i % len(pool)] for i in range(count)]
    shots = []
    for i, (a, b) in enumerate(zip(marks, marks[1:])):
        span = b-a
        mid = a+int((span-1)*(.42, .61, .49, .54)[i % 4]+.5)
        guard = int(.21*span)
        hit = choose(cues, mid, a+guard, b-1-guard, round(span*.34))
        shot = dict(scene=scenes[i] if i < count else "apex", start=a, end=b, hit=hit)
        if i < count and shot["scene"] == "apex" and not (i == 0 and cards):
            # Use a thinner section range for a short entrance.
            reach = min(.9, max(.19, .27 * span / fps))
            shot["phase"] = [1-reach, 1-.56*reach, 1.]
        if i >= count:
            shot["lines"] = cards[i-count]
        shots.append(shot)
    return check(dict(fps=fps, frames=end, audio_start=data.get("start", 0.),
                      shots=shots, beats=beats, accents=accents, sections=sections,
                      confidence=data.get("confidence", 0.), bpm=data.get("bpm")))


def phases(shot):
    """Warp the specimen clock so its middle pose falls on the selected attack."""
    n = shot["end"]-shot["start"]
    mid = (shot["hit"]-shot["start"])/max(1, n-1)
    if not 0 < mid < 1:
        mid = .5
    for i in range(n):
        x = i/(n-1) if n > 1 else .5
        yield x*(1-mid)/(mid+x*(1-2*mid))
