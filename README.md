# Lamina Film

**A film starts with a change in matter.** A fold opens, a pen touches paper, a stain enters a vein. Give an AI agent a line of text and, optionally, a piece of audio. It can design the cut, render each scene in code and check the finished MP4. No reference images required.

**Visual reference** · Lamina Film is modeled on the visual style and editing rhythm of Claude’s [*Introducing Claude Opus 5.6 and Claude Sonnet 5.6*](https://www.youtube.com/watch?v=hSEQpCT99fA). This is a deliberate study of the recurring curve, the alternation between specimen and instrument, the shutter cadence and the two-line ending.

![Twelve stills from a code-rendered short, moving from tissue sections and wing membranes through analog measurement, optics, chemistry and plant vessels](docs/plates.jpg)

*Twelve selected frames from a finished film. The gallery contains stills only. All specimens and measurements are visual simulations.*

[Get the complete kit](https://github.com/matin-lauds/lamina-film/archive/refs/heads/main.zip) · [Read the skill](skills/lamina-film/SKILL.md) · [Single-file edition for chat](LAMINA.md) · [Browse 19 shots](skills/lamina-film/references/plates.md)

## Give it to an AI

**For an agent that loads skills**, install the entire [`skills/lamina-film`](skills/lamina-film) directory in its skills folder. The entry point is plain Markdown. The optional `agents/openai.yaml` provides a display name and example prompt for compatible interfaces. Other hosts can ignore it.

**For a chat assistant**, attach [LAMINA.md](LAMINA.md) or paste its contents with your brief. It includes the direction, shot recipes, timing decisions and a standalone two-shot Python example. For the full renderer, give file-capable agents the complete kit. A text-only assistant can write a runnable project and shot plan. Producing the actual MP4 requires a runtime.

**For a local editor**, download and extract the kit, or clone the repository. Use the same instructions directly, with no AI integration.

> Use Lamina Film to make a 12-second short about the moment a hidden structure becomes visible. Begin inside a silver fold. Let a chemical front enter from one side. Replace the landscape with a vein inside a petal. Keep one recording needle and no flashes. End on “Below” above “the surface”. Render a 1080p MP4 and check the cut.

> Recut for my attached track. Start 8.4 seconds into it and use the next 15 seconds. Preserve the quiet pickup. Let the pen touch the paper on the first strong attack. Carry the fluid through the rest. End with my two lines of text, staggered slightly. Keep the music and leave out additional effects.

## Render a first draft

Use Python 3.10+, FFmpeg and FFprobe. Run these commands inside a Python environment. They write a silent six-second proof, its frame plan and a contact sheet. The output paths must be new.

```sh
git clone https://github.com/matin-lauds/lamina-film.git
cd lamina-film/skills/lamina-film
python -m pip install -r requirements.txt
python scripts/film.py --engine cpu --height 288 --duration 6 --scenes lamina,vernier,reaction --cuts 2,2.96,4 --title "Fold|of Light" -o draft.mp4
python scripts/review.py draft.mp4 --plan draft.json -o draft.jpg
```

The recorder arrives at frame 50. To keep the timing, render the saved plan at full size. Add just two quiet contacts at frames 15 and 63.

```sh
python scripts/film.py --engine cpu --plan draft.json --height 1080 --effects-at 15,63 -o master.mp4
python scripts/review.py master.mp4 --plan draft.json -o master.jpg
```

### Change the soundtrack

Replace `track.wav` with a local file. A track can drive the editing without appearing in the mix. Add `--rhythm-only` to exclude it or combine that switch with `--sfx` for mechanical effects alone.

```sh
python scripts/film.py --engine cpu --audio track.wav --start 8.4 --duration 15 --scenes apex,vernier,current,lamina,chamber,bloom,reaction --title "After|the rain" -o recut.mp4
python scripts/review.py recut.mp4 --plan recut.json -o recut.jpg
```

The analyzer follows observed attacks and local tempo changes. It leaves room for uncertainty when there is no stable pulse. Edit any cut, beat or pose in the JSON plan. An existing plan locks the old timing, so create a fresh one when replacing the music.

## Inside the kit

| Resource | What it gives the director |
| --- | --- |
| [Shot cookbook](skills/lamina-film/references/plates.md) | Nineteen constructions, each with a physical process, an edit, a failure check and a variation. |
| [Editing guide](skills/lamina-film/references/editing.md) | Matching geometry, 2.5D depth, sound cues, a transition table, three worked treatments and a repair guide. |
| [Renderer manual](skills/lamina-film/references/rendering.md) | Two engines, a complete editable frame plan, optional local audio, sound effects and verification. |
| [Portable engine](skills/lamina-film/scripts/portable.py) | Seven drawings accelerated by NumPy and Pillow. A CPU is sufficient. |
| [Optical engine](skills/lamina-film/scripts/optics) | All nineteen scenes, including section sampling, fluid transport and simulated feature measurements. Install `requirements-gl.txt` and use `--engine gl` with OpenGL 4.3. |
| [Tests](tests/test_film.py) | Synthetic timing tests, exact cut boundaries, opt-in shutter contacts, title continuity and a real decode. Run `python -m unittest discover -s tests -v` from the repository root. |

![The same curved interface in blue fluid and amber crystal growth](docs/study.jpg)

*Two frames from the separate CPU study. Run `python scripts/render_study.py study.mp4` inside the skill directory to generate it locally.*

The kit uses a landscape 16∶9 camera and integer frame rates. The optional `strobe` plate contains rapid changes in brightness and is excluded from automatic selection. No music, reference footage or complete film is included.

## GitHub Packages

For projects that use npm, [configure GitHub Packages authentication](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-npm-registry#authenticating-to-github-packages) with `read:packages`. Add this scope to your project’s `.npmrc` and keep credentials in your user configuration.

~~~ini
@matin-lauds:registry=https://npm.pkg.github.com
~~~

~~~sh
npm install @matin-lauds/lamina-film@beta
~~~

To install the skill manually, copy `node_modules/@matin-lauds/lamina-film/skills/lamina-film/` into your agent’s skills directory. The package contains the Python scripts and assets. Install the rendering dependencies separately. You can also [download a release ZIP](https://github.com/matin-lauds/lamina-film/releases) without registry credentials.

## License

- The code and written guides, including the installable skill and single-file edition, are available under the [MIT License](LICENSE).
- The two gallery images, [plates.jpg](docs/plates.jpg) and [study.jpg](docs/study.jpg), are excluded from the MIT License. © 2026 matin-lauds. All rights reserved. See the [gallery notice](docs/NOTICE.md).
- Newsreader by The Newsreader Project Authors is distributed under the [SIL Open Font License 1.1](skills/lamina-film/scripts/fonts/OFL.txt).

## Acknowledgments

Special thanks to Anthropic and the creative team behind [*Introducing Claude Opus 5.6 and Claude Sonnet 5.6*](https://www.youtube.com/watch?v=hSEQpCT99fA).

Lamina Film grew out of a close, frame-by-frame study of the film’s scientific imagery, the way its compositions carry across cuts, and its editorial rhythm.

The imagery and code in this project were developed independently. Lamina Film has no official affiliation with Anthropic.

## Copyright Concerns

We respect the intellectual property of all creators. If you are a rights holder and believe that any material in this repository infringes your rights, please [contact the maintainer](https://github.com/matin-lauds/lamina-film/issues/new). We will promptly review your concerns and remove or revise the relevant material where appropriate.
