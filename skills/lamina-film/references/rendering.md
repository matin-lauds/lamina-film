# Render, modify and verify

The skill is a set of instructions with an optional local production kit. Read commands relative to the directory that contains `SKILL.md`. Use a writable project directory for generated files. When the script is installed elsewhere, substitute its full path. No reference frame, network connection, credential or image generator is needed to render once dependencies are installed.

## Environment

Use Python 3.10 or newer with NumPy and Pillow. Put FFmpeg and FFprobe on PATH. FFmpeg 5.1 or newer with libx264 and AAC is recommended. Use an isolated Python environment. On Windows the executable can be `.venv\Scripts\python.exe`. On macOS and Linux it can be `.venv/bin/python`. Use the same interpreter for dependencies and rendering.

```sh
python -m venv .venv
# Activate the environment in your shell, then choose one requirements file.
python -m pip install -r requirements.txt
python scripts/film.py --help
ffmpeg -version
ffprobe -version
```

| Engine | Requirements and behavior |
| --- | --- |
| `cpu` | NumPy and Pillow. Choose from `apex chamber lamina current bloom reaction vernier`. Suitable for a machine without graphics acceleration. |
| `gl` | Install `requirements-gl.txt` instead. Requires an OpenGL 4.3 context, ModernGL, SciPy and OpenCV. Tries the native context, then EGL. Uses all 19 mechanisms in the shot cookbook. |
| `auto` | Tries the optical renderer, then the portable one if context creation fails. An explicitly requested unsupported plate produces an error. For a plan-only pass choose `cpu` or `gl` explicitly. |

The CPU and optical renditions share framing and timing. Their internal models differ. For example, the CPU recorder moves a pen over a fixed paper field. The GPU version uses a separate instrument plate. Lock the engine for a proof and its master. Start with 288p or 540p when evaluating several alternatives. Use the full size to judge fine gratings and type. A machine limited to older OpenGL can still render the complete portable montage.

## One sentence to a cut

Translate a sentence into the order of **actions**. A brief about hidden structure can become a thin section opening, a turn in a fluid, a recording tip making contact and a chemical front. Substitute the supplied title. The program takes explicit directions, so the agent must make the creative decisions.

```sh
python scripts/film.py --engine cpu --height 288 --duration 6 --fps 25 --scenes lamina,vernier,reaction --cuts 2,2.96,4 --title "Fold|of Light" --effects-at 15,63 -o fold.mp4
python scripts/review.py fold.mp4 --plan fold.json -o fold.jpg
```

The first three scenes begin at F0, F50 and F74. A fourth scene with a two-line title begins at F100. The two clicks fall on F15 and F63. There are 150 frames. The vertical bar must stay inside quotes. Repeat `--title` for multiple cards. Omit it for no editorial copy. The simulated instruments can display numbers. If no markings are allowed, omit `track`, `echo` and `vernier` as well.

The included Newsreader typeface covers Latin lettering. Use `--font path/to/font.ttf` for other coverage, then inspect the actual glyphs, shaping and line lengths. Avoid splitting an unbreakable word with a forced wrap. The rasterizer scales both rows together, shifts their optical centers and staggers the fade. A typeface file is unnecessary when there are no titles.

## Plan the music

Use a local audio file or the first audio stream of a local video. The program does not fetch a track. An explicit duration caps the excerpt. If the selected audio ends earlier the initial plan uses the available interval. Omitting duration with audio selects the remaining track, which can make a long render. For a teaser choose a bounded excerpt unless the whole piece was requested.

```sh
python scripts/analyze_beats.py local.wav --start 12.5 --duration 16 -o beats.json
python scripts/film.py --cues beats.json --engine cpu --pace measured --scenes apex,current,lamina,vernier,chamber,bloom,reaction --title "After|the rain" --plan-only -o edit.json
python scripts/film.py --plan edit.json --engine cpu --audio local.wav --height 540 -o rough.mp4
python scripts/review.py rough.mp4 --plan edit.json -o rough.jpg
```

The analysis file holds `start` in **source seconds**, `duration` and three arrays in **excerpt-relative seconds**. `beats` are attacks supporting a local pulse. `accents` are salient attacks. `sections` are candidate structural breaks. `tempo_segments` can expose a change that the single longest-run BPM obscures. The phase is the first supported beat. Inspect it before calling it a downbeat. The detector uses a 5 ms hop, five frequency bands and a continuity score. A confidence value below 0.45 suppresses automatic beat use. No confidence score can certify musical interpretation.

- `--bpm 96` supplies a soft hint for actual audio. It cannot set phase. For a recording with no clear pulse, provide manual cues or `--cuts`.
- `--pace linger`, `measured` and `brisk` change target density when the shot list is automatic. Naming scenes fixes their count. Use `--cuts` for exact lens changes.
- `--rhythm-only` uses the supplied track for timing and excludes it from the output. Combine it with `--sfx` for only generated sounds. Without audio or effects the MP4 has no audio stream.
- `--effects-at 15,63` schedules just two contacts in **global output frames** and implies `--sfx`. On a later render, pass `--sfx` again to activate the plan's saved `effects` list. Without a list it adds sparse clicks on selected actions. The mix attenuates a supplied track slightly when effects are enabled. Check the decoded result.
- A user may supply this minimal cue file by hand. Beat and accent arrays may be empty. Times outside the excerpt are ignored.

```json
{
  "start": 1.8,
  "duration": 6.0,
  "beats": [0.32, 0.94, 1.56, 2.18, 2.80, 3.42, 4.04, 4.66, 5.28],
  "accents": [0.32, 2.18, 4.04],
  "sections": [2.18, 4.04]
}
```

When changing tracks, clear the old plan from the command and run the analysis on the new excerpt. An existing plan always wins over any audio attached at render time. A shorter replacement track on a locked plan is padded with silence. If the brief requires exact music alignment, fix the excerpt first.

## Make a frame-level revision

A normal render creates a same-stem JSON plan. `--plan-only -o name.json` writes a plan without making a film. `--plan name.json` consumes it without writing another copy. The plan never embeds media, input paths or font binaries. Save the source choice, engine, seed, font, sound flags and target size in your production notes. Pass them again for the final render. Existing outputs are preserved.

A plan's `fps` is an integer, `frames` is a count, and `audio_start` is the absolute source offset in seconds. All other timing, including top-level beat lists, is in **global frame indices**. Every shot is a half-open interval [start, end). Include exactly one global hit in the visible frames. A continuous shot uses a monotone clock with its middle pose on an interior hit. A one-frame exposure uses the middle pose alone. A boundary hit should use the matching entry or exit pose.

Here is a complete replacement for the four-shot cut above. The recorder takes over at F50 and the tip dips at F63. Its last pose is trimmed to avoid repeating the gesture. Change the end of one shot and the start of its neighbor together. For a continuous join between two title cards, keep the last phase of one and the first phase of the next equal.

```json
{
  "fps": 25,
  "frames": 150,
  "audio_start": 0,
  "effects": [15, 63],
  "shots": [
    {"scene": "lamina", "start": 0, "end": 50, "hit": 15, "phase": [0.08, 0.41, 0.88]},
    {"scene": "vernier", "start": 50, "end": 74, "hit": 63, "phase": [0, 0.61842, 0.78947]},
    {"scene": "reaction", "start": 74, "end": 100, "hit": 88},
    {"scene": "apex", "start": 100, "end": 150, "hit": 123, "lines": ["Fold", "of Light"]}
  ]
}
```

```sh
python scripts/film.py --engine cpu --plan revised.json --sfx --height 1080 -o revised.mp4
python scripts/review.py revised.mp4 --plan revised.json -o revised.jpg
```

Each `phase` is the first, hit and last pose in the unit interval. Use a descending triple to reverse a reversible optical pass. Do not reverse physical growth casually. The optional `strobe` plate can take `"contacts": [165, 171, 179]` when those frames belong to its span. Separate closures by at least one open exposure. For a soundtrack the planner can pick measured contacts. Without cues a mechanical exposure table is sampled at the new shot length. Retiming can skip or prolong stops. Use explicit contacts to guarantee their count, inspect the result and warn the viewer about rapid brightness changes. Strobe is excluded from automatic selection.

## Change the drawing itself

- **Portable route.** In `scripts/portable.py`, add a name to `SCENES` and a tonal ramp to `INKS`. Inside `samples`, generate one scalar density field per requested time in the same specimen coordinates. Reuse the existing texture seeds, vignette and grain. Register the name in `scripts/score.py` and require `--engine cpu` for a CPU-only addition. An even simpler variation is to modify the material field of an existing scene in a project copy.
- **Optical route.** Start with a variation of `optics/shots/lamina.glsl`. Write `vec3 disp(vec2 p)` using the fields supplied by `shared.glsl`. The origin is at frame center. `u` is the calibrated pose. `frame` selects optical samples internal to a plate. `cameraFrame` in the finishing shader counts actual output frames. Artifacts in continuous motion usually come from confusing the last two. For a new registration update `score.py`, `calibration.py` and the indexed grade arrays and branches in `finish.glsl` together. Do not move a numeric plate ID without updating every caller. For a one-off variation, replace the existing drawing under the same ID in a working copy.
- **Multiple layers.** Draw density or birth time into a floating-point buffer. Convert it to radiance after applying visibility and focus. A transparent cell boundary, pigment front and recording mark have different meanings and should use separate buffers. Project any derived readout through the same camera and distortion as the specimen.
- **Standalone study.** `python scripts/render_study.py pair.mp4` makes a four-second, two-shot CPU study at 25 fps. With `--plan edit.json` it uses the internal boundary nearest 46% of the film and the span's interior hits. It always has two subjects. Use `film.py` for the full shot list and titles.

The supplied camera is horizontal 16∶9. The output clock accepts integer frame rates. For a fractional delivery rate, implement rational timestamps in the plan, renderer and verifier together. Merely changing container tags causes drift. Rendering a long film costs roughly proportional to pixel count times frame count. Avoid running a whole song just to test the first five seconds.

## Verification and handoff

`review.py` fully decodes the streams, checks presentation timestamps, duration, audio padding, H.264 and pixel format, reports color metadata and the position of the MP4 index, and optionally extracts a sheet at shot hits. The sheet samples at most 24 shots. A synchronized container can still contain badly timed action. Inspect the boundary frame, the hit, the frames before and after both, and a slow playback with the intended sound. Check actual title scale, exposure changes and cell texture at final resolution.

If a monitor cannot display the movie, extract a short range instead. This example extracts frames 48–52 around the revised recorder entrance into a new directory.

```sh
mkdir boundary
ffmpeg -n -i revised.mp4 -vf "select='between(n,48,52)'" -fps_mode passthrough -start_number 48 boundary/f%03d.png
```

For delivery provide the master, plan and any custom sources. Use a ZIP when the host only offers inline playback and the user needs a file. Reopen the ZIP and verify its contents. Keep local drafts, comparison footage and user audio outside a public repository unless publication of those items was specifically requested.
