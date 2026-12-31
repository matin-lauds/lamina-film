# Directing a film across scales

Use this when building the first cut or fixing a sequence that feels generic, cluttered, static or overly close to its reference. The numeric examples are starting points. The final test is whether one action reads in the time the viewer has.

## Give the film a question

Choose a visual question that can be answered with changing matter. “What is hidden inside this line?” leads from a folded section to branching veins, then to an instrument that measures the gap. “What travels through still material?” can begin with an almost invisible fluid interface and end with a visible chemical front. Avoid placing a logo inside a specimen to explain the connection. A cut can do the work.

With only a brand name, use the spelling as supplied and keep other copy out. If given a short line and a name, try two separate cards. The first can ask the question. Let the second identify its author. If there is no title, finish on a resolved pose with room for a loop.

## Build a shot ledger

Write the film as intervals on one clock. Frame zero is the first displayed image. Frame 25 at 25 fps starts at 1.00 seconds. In [34, 48), frame 47 is the last visible frame. Send each plate renderer its own normalized time. Keep the edit, shutter contacts, music offsets and title envelopes in output frames.

A useful working row includes an entrance state, event, exit state and the feature the next shot inherits. A vague verb like “move” conceals the difficult decision.

| Frames at 25 fps | Picture | Hit | What crosses the cut |
| --- | --- | --- | --- |
| [0, 30) | A pale sheath separates from its darker fold | 17, first clear gap | A double edge slopes down to the right |
| [30, 55) | A dye band follows the same slope and curls back | 43, the band pinches | The small triangular gap inside the bend |
| [55, 76) | A branch forks into that gap | 64, first daughter branch | The diagonal of the upper arm |
| [76, 108) | A pen tip at that angle writes one kink | 90, nib reaches the kink | The ink line becomes a membrane |
| [108, 164) | A new section deepens under settled type | 133, held reading pose | The half-open fold returns to the first frame |

Do a second pass with the shot names hidden. Two adjacent frames that both read as “blue dome with a moving white edge” need a new mechanism. In a strong pair the *relationship* survives, even though the materials differ.

## Compose a family of contours

1. Place a guide at the crown, then at a left and a right shoulder. For the widescreen study, try normalized screen coordinates (0.46, 0.56), (0.18, 0.66) and (0.82, 0.70). These are landmarks, not a mask.
2. On a shot that needs a strong match, aim for an initial crown discrepancy of about 1–3% of picture height. The viewer tracks a short tangent and the location of contrast. A sharply pointed peak can feel misregistered at identical coordinates. Compare silhouettes with their interiors blurred.
3. Give each medium its own boundary condition. A vein can fork. A drum remains circular. A liquid sags between supports. A crystal crosses the edge in separate growths. A pressure field bends the material above the edge. Preserve horizontal room for those differences.
4. Let something happen above the curve when there is a reason. A daughter branch, an unfocused second sheet or a recorder stylus gives the frame depth. Remove unrelated pollen, generic stars and large UI overlays. Leave a quiet pocket where titles will eventually sit.
5. In a portrait composition recalculate the camera and the three landmarks inside the narrower gate. Place the critical action near center and reduce lateral separation of the titles. The included renderer is 16∶9. A true vertical commission requires a fresh layout, camera math and title proof.

## Make the volume legible

Layer the shot by occlusion and internal scale. A rear sheet carries a low-frequency suggestion of a related structure. A sharp section carries the narrative. A nearby wall interrupts only part of the section and goes soft outside its focal slice. All three should share the same light direction. As a starting point at 1080p, test 3–8 px of blur on the rear sheet, under 1 px at the selected wall and a local 1–3 px blur on near occluders. Look again after encoding. Keep the focal layer sharp enough to survive a phone preview.

**Texture registration.** Generate a deterministic material field once per specimen. Sample it at the coordinates of that material, including any displacement or fold. Apply a continuous warp before evaluating cell boundaries. For a long strip, carry the same texture coordinates across its join. Clamp nonperiodic textures and generate sufficient overscan. For a genuinely periodic surface, match values and derivatives across the wrap. Use mip levels for fine striae and oblique detail. Check a 200% crop for vertical seams, crawling lines and clipped overlays.

**Color and detail.** Choose a dominant ink and a lighter related value. Reserve one secondary hue for an event. Use broad low-contrast tissue behind thin bright walls. Preserve texture on both sides of the black point. A red reaction should show different arrival times and reaction rates. A moving translucent red rectangle flattens both volumes. For a single luminous shutter, keep the warm mechanical exposure distinct from the darker field. Do not apply one global dimming pass to the entire film.

**Three different clocks.** The physical process advances through specimen space. The detector samples that process in discrete exposures. Fine sensor grain changes on the output clock. A held detector image can retain slight grain, while a line anchored to the specimen must stay attached. Skip motion blur on numerical updates. For continuous drawings with thin, fast edges, average two or three subframe samples across roughly half a frame. Keep samples on the same side of a cut.

## Cut by correspondence

| Pair | Carry | Change | Practical check |
| --- | --- | --- | --- |
| apex → cotyledon | Fork under the fold | Section depth becomes lateral vein growth | Match two stem directions at the join |
| venation → wingscale | Oblique rib angle | Transmitted light becomes overlap and occlusion | Drop one family of lines before the second arrives |
| cotyledon → track | An actual vein junction | Detail becomes a coordinate reading | First reticle must land on a visible feature |
| track → vernier | Moving contact and slope | A digital sample becomes a trace on paper | Compare the last marker and the first tip in a two-frame flip |
| vernier → chamber | Ink tangent | Paper disappears, a curved trail remains | Let the trace finish before changing scale |
| current → reaction | Direction and rolling shear | Dye develops behind the front | Match the leading shoulder and preserve an eddy |
| reaction → capillary | Pigment and threshold | Dense liquid becomes a thin stained section | Shift from field to edge while red is still localized |
| capillary → passage → echo | One channel | Cross section becomes a longitudinal bundle, then a depth reading | Leave a branch at the probe's landing point |
| pappus → bloom | Orientation of a ray | A soft filament becomes a growing crystalline arm | Separate softness, density and speed |
| wingscale → strobe → bloom | Fine grooves and warm edge | Rotation, interruption, then growth | Use the closed exposure as punctuation only if requested |
| echo → apex | Narrow double edge | Measurement marks disappear into unmarked tissue | Give the eye a clean beat before type |

Use a straight cut for most strong correspondences. If the eye loses a boundary, try the following in order.

- **Slip the pose.** Change the incoming phase until the tangent lands. Keep the music marker fixed.
- **Prepare the cut.** Borrow a small part of the next color during the final two to four frames. Keep the outgoing structure intact. The new layer can arrive slightly soft and settle over the first three frames.
- **Bridge one detail.** Carry just the curve, thin trace or dry contact sound for one or two frames. A double exposure of two busy fields creates a third unwanted image. Check every blended frame.
- **Create a deliberate break.** A mechanical interruption can separate two motifs that share no tangent. Avoid using the same interruption to hide every weak cut.

These are editorial choices. The stock renderer joins shots with direct cuts. For custom bridges, change the final compositor or hold one outgoing layer briefly in a buffer. Blend in linear light, crop to the shared edge and keep the count unchanged.

## Retiming to new music

Start with the local excerpt. Listen to its entrance, first substantial attack, change in instrumentation, rest, strongest accent and tail when playback is available. If you cannot listen, state that the cues were measured automatically. The audio analyzer measures spectral attacks in overlapping bands. It can miss soft attacks, track subdivisions or mistake a strong pickup for a downbeat. A tempo estimate is a suggestion. Verify a suspected pulse against at least two separated phrases.

| Observation | Editorial move |
| --- | --- |
| Quiet pickup | Show a section already in progress. Let the first clear change coincide with the first reliable attack. |
| Strong pulse around 70 BPM | Open with one or two beats per subject. Use internal events on offbeats. |
| Dense pulse around 150 BPM | Try groups of three or four pulses for complex views. Split a single group near the crest. |
| Speed change | Use the detected times in each region. Preserve the new phase after the break. |
| Long rest | Keep a living hold. Avoid building cuts from extrapolated beats in the gap. |
| No reliable pulse | Map phrase arrivals, visible contacts and held poses manually. Remove accidental mechanical regularity. |
| Percussion over sustained harmony | Align one closure or nib contact with the attack and let the longer harmonic texture support growth. |
| Sound effects alone | Use several quiet regions. A two-part latch can have a sharp contact and a weaker return 18–35 ms later. |

The audio offset is measured **once**. For a cue at source time 13.347 s, an excerpt beginning at 10 s and a 25 fps output, the relative cue is 3.347 s. Its closest frame is 84, displayed at 3.36 s. The 13 ms difference is normal quantization. Keep sample-accurate audio and move the visual to its nearest frame. Do not successively round the duration of each beat. At noninteger tempo that error compounds.

Separate the cut from its visual hit. A stylus may appear six frames before the attack, touch the paper on it and rebound over the next three frames. A plate can cross the beat in silence while the next event answers it. Keep several different entrance behaviors. For example, one scene starts fully exposed with movement, another comes into focus over a still specimen, a third evolves in discrete acquisitions, and a fourth pauses on the decisive shape.

For mechanical motion, align audible contacts with the closures visible after retiming. The seven-stop pattern is one example. A three-accent phrase can have three closures. Give each closure an open exposure on at least one side. When the beat is too dense, skip subdivisions or use a non-flashing cut to a pen stroke. Inspect the impact and both neighboring exposures for duplicates. State the time of any fast flashes at handoff.

## Three complete treatments

**Small changes, 8 seconds, 25 fps, portable.** The exact seconds below are a deliberately hand-cut alternative to beat analysis. The five internal cut times include the title entrance. The first current turns a hollow in the fold. The cell walls pick up its boundary. A needle writes out that change. The diagonal from the nib reappears as a crystal arm. Return to a slow silver section for the title.

```sh
python scripts/film.py --engine cpu --duration 8 --fps 25 --scenes apex,current,lamina,vernier,bloom --cuts 1.24,2.36,3.08,4.36,5.68 --title "Small|changes" --sfx -o changes.mp4
```

**A pulse, a pause, a reply, audio-led.** Use a selected 16-second excerpt. The first three materials reveal layers. Let the detector take over on a measured accent. Leave the fluid enough time for a return flow. Use the pigment as the connection into an anatomical channel. When the track changes, recalculate the cue sheet and repeat the shot decision. Inspect the last two cards against the release of the music. Shorten the list if the soundtrack has a long rest.

```sh
python scripts/film.py --engine gl --audio sound.wav --start 4 --duration 16 --scenes apex,venation,wingscale,track,whorl,current,reaction,capillary,passage,echo --title "Below|the surface" --title "Studio|No. 3" --plan-only -o pulse.json
python scripts/film.py --engine gl --plan pulse.json --audio sound.wav -o pulse.mp4
```

**A silent instrument, 10 seconds.** Begin in a cloud chamber. Let an actual line lead to the recorder. Let its grid register briefly as an ordered surface, then break into cells. Return to branching contact points. These images keep the sense of measurement without a literal laboratory exterior. The slower ending is inside the specimen.

```sh
python scripts/film.py --engine cpu --duration 10 --scenes chamber,vernier,lamina,bloom,apex --cuts 1.76,3.88,5.40,7.36 -o instrument.mp4
```

## Review by symptom

| What feels wrong | What to inspect first | Repair |
| --- | --- | --- |
| Vast landscape | Sky, horizon, atmospheric haze, recognizable scale cues | Fill both sides with material. Add a second cell layer or a cross section. Replace an aerial road with a branching vessel. |
| Too simple | Only the rim changes | Give the interior a material process that alters a silhouette or junction. |
| Too busy | Several unrelated motions share equal contrast | Keep the winning action, reduce the second layer's bandwidth, remove the third distraction. |
| Too glossy or literal | Traveling glint and specular reflections explain all the shape | Replace them with a transmission field, section thickness and localized occlusion. |
| Unsettling texture | High-contrast repeated pits or pointed protrusions | Work with soft walls, internal striations or transparent folds. Suppress the offending frequency. |
| Analysis looks fabricated | Boxes have no landmark, values float, chart occupies an unrelated strip | Compute positions in specimen coordinates, project through the same lens and use a single scale. Mark synthetic readings in documentation. |
| Several frames feel identical | Same arc, similar interior, same camera path | Change both the process and its visible scale. Substitute a discrete measurement for one continuous morph. |
| Motion feels frantic | Every beat causes a cut or every shot traverses its entire model | Group accents, shorten the phase excursion, and make the fastest movement local. |
| Motion feels dead | Start, hit and last pose differ only in grain | Increase interior parallax or change the section depth. Keep the camera nearly fixed. |
| Type feels pinned | Both lines pop in on a cut or float throughout the hold | Offset their entries by a small fraction of a beat, settle, fade lower line first. |
| Texture seam or tracking drift | A fixed vertical line, clipping or a marker slides off its feature | Examine raw and graded frames at the same time. Keep sampling, overlays and lens displacement in the same coordinate system. |

Finish with a small sheet of distinct shots, then check a short strip around each disputed edit. Never use attractive stills alone to certify the motion.
