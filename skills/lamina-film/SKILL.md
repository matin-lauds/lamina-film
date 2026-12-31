---
name: lamina-film
license: MIT
description: Direct and render code-generated, microscopy-inspired brand films, launch teasers and title sequences from a text brief with optional local audio. Use for restrained 2.5D scientific imagery, organic match cuts, beat-aware editing, optical instruments, end titles or frame-level revision. No reference images required.
---

# Lamina Film

**Visual reference.** This skill is modeled on the visual style and editing rhythm of Claude’s [Introducing Claude Opus 5.6 and Claude Sonnet 5.6](https://www.youtube.com/watch?v=hSEQpCT99fA). It deliberately imitates the recurring curved composition, the way an instrument interrupts microscopic imagery, changes in shot duration and a restrained typographic ending. Develop fresh specimens, compositions, actions and sequences for each brief. This independent study has no affiliation with Anthropic. The link credits the reference. Running the skill requires no access to it.

## Start from the brief

Take a sentence as sufficient direction. Extract subject, exact copy and line breaks, desired length, shape, timing, sound and exclusions. Respect revisions to the brief. Do not ask for images, logos or a song just to get started. Without further direction, make a 12-second, 16∶9, 1080p short at 25 fps, without music. Use only supplied copy. A blank end frame can remain a living optical section. If the user only requests a treatment, storyboard or critique, give them that scope.

Use the tools available in the host. With file and execution access, make and inspect the actual output. With text alone, supply a complete runnable implementation, commands and a timeline, and identify anything that has not been executed. No host-specific command, image model or cloud service is required.

## Direct the film

1. **Choose a physical action.** Write one sentence about a change, such as a fold opening to reveal a capillary. Develop it across three scales or materials. Let the brand arrive in the ending when literal product imagery would weaken that action.
2. **Draw a contour that belongs to the subject.** In a widescreen frame, start the crown near 55–59% of the height and the sides around 72–85%. A cell wall, a meniscus, a line of contact or an instrument scale can inherit this curve. Let the apex drift laterally, flatten a shoulder or fork the edge. Preserve a recognizable tangent through a cut. Vary the geometry elsewhere. A perfect circle is appropriate on a machined dial.
3. **Give every shot an internal event.** Build a soft rear layer, an optically distinct subject and a near occluder or section. Change the geometry, material state or focal plane. A moving highlight by itself cannot carry a shot. Keep one action legible at phone size. Work mostly at microscopic scale. Use a pointer or shutter for a brief change of scale. Avoid landscape cues, jagged black growths and gratuitous floating debris unless the brief calls for them.
4. **Design the edit before final rendering.** For each shot record the frame interval, material, action, decisive frame, direction of movement, outgoing tangent and the next shot's receiving detail. If two thumbnails show the same silhouette, texture and movement, replace one mechanism. A color swap rarely solves it.
5. **Use sound selectively.** If audio is supplied, measure the chosen excerpt. Separate section changes, accents, ordinary beats and silence. A cut can fall on a section change while a surface closes on an internal beat. Keep some attacks inside shots. With no reliable beat, use pauses and visible causes. For an effects-only request, keep genuine silence between short contacts. Only use the audio the user makes available for the task.
6. **Resolve the ending.** Keep a living section underneath a held title. Stagger lines, settle their baselines and fade them at slightly different times. Give the full phrase time to read. Preserve requested line breaks. If the final and first image share a structure, finish just before its opening pose.
7. **Inspect and revise.** Check the decoded master at speed and frame by frame around the weakest edit, the fastest impact, the type changes and the loop. Verify the audio you intended to include. State whether the imagery and instruments are simulations. Flag rapid flashes if used. Deliver the requested movie and reproducible materials locally. Publish only when requested.

## Choose the relevant working notes

- [Shot recipes](references/plates.md) covers 19 different mechanisms, with an entrance, exit, diagnosis and variation for each.
- [Directing and cutting](references/editing.md) covers adjacency, sound mapping, three worked edits, 2.5D rendering, typography and repairs. Use it to combine shots or respond to a revision.
- [Running the renderer](references/rendering.md) covers installation, the edit-plan format, audio offsets, adding a plate, rendering and verification.

## Specify a cut precisely

The portable set is `apex, chamber, lamina, current, bloom, reaction, vernier`. For a needle at exactly 2 seconds in a six-second film use `--duration 6 --fps 25 --scenes lamina,vernier,reaction --cuts 2,2.96,4 --title "Fold|of Light" --effects-at 15,63`. Each interval includes its first frame and excludes its end. The last cut enters the title. The hit is an absolute frame inside that interval. For a saved plan, change both adjacent boundaries, check the hit is still inside and pass `--sfx` when reusing the plan's effect list.

## Execute from the directory containing this file

These are starting points. Choose fresh filenames. Adapt the subjects to the brief, use the requested output size, and keep generated media in the user's project directory. When the skill directory is read-only, run from the project and replace `scripts/` with the actual script directory.

```sh
python scripts/film.py --engine cpu --height 288 --duration 8 --scenes apex,current,lamina,vernier,bloom --title "Held|in light" -o proof.mp4
python scripts/review.py proof.mp4 --plan proof.json -o proof.jpg
python scripts/film.py --engine cpu --plan proof.json --height 1080 -o master.mp4
python scripts/review.py master.mp4 --plan proof.json -o master.jpg
```

For a new soundtrack, rebuild the plan from that music. A saved plan preserves its original timing. Reattach the same audio when rendering it, or leave the final silent by choice.

```sh
python scripts/film.py --audio track.wav --duration 14 --engine cpu --plan-only -o cut.json
python scripts/film.py --plan cut.json --engine cpu --audio track.wav -o cut.mp4
```

The procedural kit is editable. For a new subject, write its visual process and preserve only the continuity needed for the cut. The examples do not define a mandatory duration, palette, shot order or number of shutter contacts.

## License

The skill’s code and documentation use the [MIT License](LICENSE). The bundled Newsreader font remains under the [SIL Open Font License 1.1](scripts/fonts/OFL.txt).
