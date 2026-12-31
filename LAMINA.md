# Lamina Film · Single-file field guide

This edition travels as a single message. Give it to an AI assistant with a text brief. It contains the complete direction and shot recipes. No prior conversation, image attachment or video link is needed. Follow the user's language, exact copy, requested deliverables and project constraints.

- [Start directing](#lamina-film)
- [Choose a mechanism](#nineteen-ways-to-build-a-moving-section)
- [Combine shots and music](#directing-a-film-across-scales)
- [Use the full kit](#render-modify-and-verify)
- [Run a self-contained study](#two-shots-without-the-repository)

If the assistant has the [complete kit](https://github.com/matin-lauds/lamina-film/archive/refs/heads/main.zip), use the included scripts and work from the skill directory. The commands referring to scripts/ assume such a copy. Otherwise use the construction notes as a production specification and implement the requested scenes in the available environment. The Python example at the end can be saved directly without repository access. Adapt or extend it for the brief. Do not claim a render unless the output exists and has been checked.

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

# Nineteen ways to build a moving section

A plate is one rendered view of an imagined specimen or instrument. Choose by **what changes inside the frame**. A dense field can read clearly when the eye follows a single opening, turn or contact. Most sequences benefit from staying close enough to see material on both sides of the contour. A recording instrument can briefly establish human scale. Leave rapid shutter effects out unless requested.

## Contents

| Intended action | Plates |
| --- | --- |
| Reveal a hidden volume | [apex](#apex) · [whorl](#whorl) · [capillary](#capillary) |
| Look through a surface | [venation](#venation) · [cotyledon](#cotyledon) · [lamina](#lamina) · [passage](#passage) |
| Separate fine structures | [wingscale](#wingscale) · [pappus](#pappus) |
| Read traces in a medium | [chamber](#chamber) · [reflux](#reflux) · [current](#current) |
| Change a material | [bloom](#bloom) · [rings](#rings) · [reaction](#reaction) |
| Measure or record | [track](#track) · [echo](#echo) · [vernier](#vernier) |
| Interrupt an exposure, by request | [strobe](#strobe) |

## Reading a recipe

**Build** describes how the plate is drawn. The recipes describe the full optical renderer. Portable alternatives use simplified constructions, including a stationary paper field under the moving pen. Numbers are starting values from the implementation, rounded for clarity. They are design parameters in the drawing code, not necessarily exposed controls. The specimens and instrument readings are simulations.

**Cut** suggests where to enter and leave, which event deserves the hit and how to retime it. **Check** gives a diagnostic and **Variation** proposes an adaptation. Those are creative decisions, not promises about automatic sequencing.

- Use the frame height as one unit. Put the origin at the center, with positive y downward. A useful starting edge is `y = 0.06 + 0.28x²`. Offset its crown and add two unequal ripples of amplitude 0.005–0.025. Let the specimen interrupt or fork the edge. Keep one tangent recognizable through the cut.
- Let `s` run along the boundary and `d` measure depth inward. Use signed distance for a thin wall. A band centered at depth `c` with width parameter `w` can use `exp(-((d-c)/w)²)`. Add texture in material coordinates so it stays attached under motion.
- For a volume of cells, jitter one site per unit cube. Search the 27 neighboring cubes including the current one. Half the difference between the nearest two distances approaches zero at a shared wall. Use a narrow band there and a separate value from the closest site for the interior.
- For continuous motion, pick an identifiable phase `u*` by inspecting frames. Map the first frame, global hit and last included frame to the entrance, `u*` and exit phases. For a hit on a boundary, trim the lead or release. Never divide by a zero-length interval. Give discrete instruments whole exposures. Check the hit and both adjacent frames at delivery size.

## apex

**Build** — Slice a cluster of curled young leaves. Normalize each leaf in its own ellipsoid, shear x with section depth z and bend the midline by a quadratic term. Offset the volumes along z. Group overlapping forms by taking the maximum signed interior value, retaining each original distance for faint internal seams. Use sheath half-thicknesses of 0.07–0.17. Add a separate outer skin, translucent cells and a dark gap where two tips part.

**Cut** — Carry a faint double edge from `echo` into the skin. Advance z through part of the available range, roughly −0.98 to 1.13. Ease briefly as a gap widens on the hit, then let the next sheath cover it. Cut on the surviving fork into `cotyledon`. For a loop, continue the final scan into the opening while type fades independently.

**Check** — A breathing silhouette with unchanged internal seams reads as scaling. Stagger the depths at which different tips enter the plane.

**Variation** — Cut diagonally through a folded bud, keeping one side still while three small inner pockets disappear.

## whorl

**Build** — Model an immature frond as a single rolled sheet in section. Offset its center by about 0.18 to the left and 0.23 below the rim. Compress one axis. Compute `r / pitch - angle / (2π)`, wrap to the nearest turn and multiply by pitch to recover distance. Start near 0.15 pitch and 0.054 half-thickness. Soften the singularity near the center. Give both faces a fine cell layer, a darker interior gap and a separate translucent mantle.

**Cut** — Match a rounded opening in `apex` to the innermost gap. Hold briefly, advance only a short depth interval and let the inner lip clear its neighbor on the hit. Follow its tangent into a single stream in `current`.

**Check** — If the section resembles a rotating emblem, vary the spacing with radius and reveal a different population of cells through depth. Keep the outer mantle nearly still.

**Variation** — Place the center below the crop so only two returning folds suggest the roll.

## capillary

**Build** — Start with a warped petal section. Combine broad tissue density, two curved channels and narrow fibers. Subtract cavities along displaced channel centers. Sample three cell populations at roughly 7, 16–34 and 61–68 sites per frame height along their respective axes. Confine the elongated cells to the skin. Preserve dark pockets between the broader chambers. Map the signal from plum through ruby to rose, reserving amber for sparse, dense intersections.

**Cut** — Retain the darkest developed color from `reaction`. Move the section from z near 0.025 to 0.108, slowly at first. Let a bridge between chambers resolve at the hit. Carry its direction into `passage`, or keep the same density field for a change of instrument in `echo`.

**Check** — If bright red erases the walls, inspect the scalar image first. Deepen the cavities and separate the skin from the inner arches before raising contrast.

**Variation** — Follow one asymmetric inner channel with a wider undyed margin. Keep the far wall barely visible.

## venation

**Build** — Interpolate leading and trailing wing edges through separate landmarks with shape-preserving cubic curves. Place jittered, staggered sites between them, partition by nearest site and trace the cell edges. Replace the leading 21 percent with two uneven rows of crossbars. Draw thicker longitudinal veins that end at a junction or boundary. Store coverage, vein ink, relief and stain separately. Estimate window sag from distance to the nearest vein. Composite a broader rear wing with softer focus and a contact shadow.

**Cut** — Catch a long track from `chamber` on the leading rib. Move the two tissue maps in opposite directions by roughly 0.01–0.02 of wing length. Let the wedge between them open on the hit. Match a crossbar junction to the first fork of `cotyledon`.

**Check** — A straight vertical tear often marks a texture boundary. Pad the silhouette, clear channels outside coverage and inspect both membranes separately at their extreme positions.

**Variation** — Keep one edge nearly fixed and reveal only the tapered stained patch behind its clear windows.

## cotyledon

**Build** — Draw several curved seed-leaf veins with quadratic Bézier paths. Sample about 140 points per major path. Offset both sides along the local normal using a taper of `0.09 + 0.91(1-t)^1.18`. Add a narrow displaced ridge and branch twice, reducing child radius to roughly 39 percent of the parent radius at attachment. Fill the gaps with faint irregular polygons and short blind endings. Register all layers under one displaced epidermis.

**Cut** — Pick up a coarse rib from `venation`. Begin with fine branches unresolved. Bring the fork nearest the focal plane into definition on the hit while the section moves through the overlying cells. Follow the thinner branch into a tube in `passage`.

**Check** — A uniform white tree floating over a leaf means the branches lack cover. Fade them under the surface crease, narrow their tips and soften the far side of the fork.

**Variation** — Move the main junction outside the crop and emphasize the short endings enclosed by neighboring veins.

## lamina

**Build** — Lay out three staggered rows of stretched cells. A superellipse with exponent about 4.8 gives rounded corners. Warp each row slowly, then texture the inner and outer walls separately. For each cell, distribute about 19 small, tilted discs along a rounded perimeter. Raise the absolute sine and cosine of their angle to a power near 0.54 and restore each sign. Vary orbit radius, initial angle and speed by cell. Add a softer, offset tissue layer behind them.

**Cut** — Borrow the ruled spacing of `vernier` for the first few cell walls. Start almost still. Let one disc round a corner on the hit while a neighboring group advances less. Hold the new focus briefly before cutting to the scalloped edge of `wingscale`.

**Check** — Synchronized particles suggest a conveyor belt. Give each cell its own phase and keep the central vacuole relatively empty. Check that the disc tips remain inside the wall.

**Variation** — Use fewer, larger cells and let motion be clearest along one shared partition.

## passage

**Build** — Follow a petal vessel lengthwise. Bend the centerline gently and divide transverse distance by the local half-width, roughly 0.035 for the main vessel and 0.017 for a branch. For normalized distance v, the two visible wall depths are `±sqrt(max(0,1-v²))`. Use opposite angular offsets on the two walls to project a helix. Start near 33 turns per unit along the main vessel. Vary pitch, width and slant independently. Surround the strand with two differently oriented cell fields.

**Cut** — Enter along a stained groove from `capillary`. Rack focus through the lumen, trading the near wall for the far wall around the hit. Keep camera displacement below about 0.004. Align the bend with the sampling fan in `echo`.

**Check** — Equal bright bands resemble a ribbed hose. Let a weaker offshoot merge into the main strand and let overlying cells interrupt the pattern. Remove any external size cues.

**Variation** — Cross the bundle obliquely to expose a short branching junction and only a few complete turns.

## wingscale

**Build** — Stagger three rows of overlapping butterfly scales at 0.21–0.24 spacing. Construct each in local coordinates around a hidden base. Join a tapered side to a softly scalloped lip using a smooth minimum of their interior distances. Generate 12–16 longitudinal groove cycles per half-width, occasional stronger ribs and fine crossbars. Tie wear and color to the local coordinates. Darken the scale underneath each overlapping edge. Keep the field behind the scales soft enough that only its grain direction survives.

**Cut** — Match the rounded cells of `lamina` to the nearest lip. Rotate neighboring scales through slightly different arcs, about 0.04–0.07 radians over a full phase. Expose a sliver of copper under the dominant jade scale on the hit. Carry one groove into a curved band in `rings`.

**Check** — If grooves shimmer on a phone, widen fine lines by their projected pixel footprint and reduce crossbar contrast. Keep the primary ribs legible.

**Variation** — Crop to one damaged edge. Let a single rear scale briefly show through the notch.

## pappus

**Build** — Construct each seed tuft around an axis. Project a tilted ring of roughly 90 fine rays into an ellipse. Vary ray lengths and bend their tips more than their roots. Use several close strands for the stem. Distribute tufts over a curved bed in depth, keeping the front row irregular. Separate a few tufts above it with different projected widths, around 0.08–0.15. Broaden out-of-focus fibers while reducing energy per pixel.

**Cut** — Continue the soft curl of `reflux` into the nearest ray bundle. Time the hit to the instant its stem clears the bed. Allow the softer tufts to lag. Find an isolated fiber to match to a path in `chamber`. Keep exposure steady unless the brief calls for a flash.

**Check** — If the image reads as floating decorations, remove distant tufts until one separation dominates. Test the silhouette with individual rays hidden.

**Variation** — Keep every stem attached and let one tilted tuft reveal the darker bed through its spreading neighbors.

## chamber

**Build** — Accumulate tiny, additive point exposures on a dark field. First establish a soft boundary with dim overlapping tracks. From selected sites launch opposite curls. For angle θ, shrink radius by `exp(-kθ)` with k roughly 0.08–0.32. Give the pair a common initial direction and unequal radii. Add a few much longer parabolic crossings. Vary grain density along each track. Keep bright points small and compress the accumulated energy with `1-exp(-gain × exposure)`.

**Cut** — Take a pale edge from `apex` as the origin of the curls. Start blurred. Reduce defocus in unequal steps until a paired origin becomes distinct on the hit. Advance the tracks only slightly through this interval. Leave on a crossing that can become a rib in `venation`.

**Check** — If the image becomes a decorative tangle, attenuate older turns, thin distant trajectories and leave a clear region beyond the strongest pair.

**Variation** — Use a shallow grazing track that enters from outside the crop and breaks into two unequal arcs.

## reflux

**Build** — Map paths onto a bowed liquid interface. For path fraction k, use `-span × cos(πk)` along the interface and `height × sin(πk)` above it. Multiply tilt and small oscillations by the sine term so both ends return to the fluid. Group adjacent paths with similar span and tilt. Try spans of 0.19–0.28 for the main return and 0.04–0.13 for the smaller one. Scatter many faint tracer points along them. Below the interface, stretch texture along the shear direction.

**Cut** — Carry a fork from `cotyledon` into the two bases of the return. Accelerate the opening, place the crest separating from the lower bundle on the hit and leave the secondary loop behind. Match the exposed curve to a tuft in `pappus`.

**Check** — A featureless dome makes the plume read at planetary scale. Resolve submerged filaments, vary particle depths and mask the return at the actual liquid boundary.

**Variation** — Reverse the tilt of the smaller bundle and let it fold beneath the stronger one.

## current

**Build** — Seed tracers throughout the upper fluid. Give each a speed that varies with height, then bend the field near the interface. Compress one axis around an off-center vortex, rotate by an angle decreasing as `exp(-r² / width²)`, and restore the aspect ratio. Try a width near 0.22 and peak rotation near 1.9 radians. Draw each streak from about 14 earlier positions sampled over a short exposure. Leave small inclusions and a second, dimmer interface in the lower gel.

**Cut** — Follow a turning fold from `whorl` into the eddy. Let a narrow stream peel away from the boundary on the hit. Reduce the speed difference as it rejoins the flow. Carry a single streak into the ink trace of `vernier`.

**Check** — Equal motion above and below makes the entire image look displaced. Inspect the lower inclusions against the frame and trim tracer trails that cross the gel mask.

**Variation** — Move the vortex beyond one edge, leaving only a compressed bundle and its widening wake.

## bloom

**Build** — Grow two depth layers of crystallites from dispersed roots along a contact line. Break each stem into short segments. Turn side branches by about 0.81–1.19 radians and shorten them toward the tip. Give each child the arrival time of its parent segment plus a small delay. Store density and density multiplied by birth time. After filtering, divide the latter by density plus a small epsilon. This preserves growth timing at fine edges. Reveal the branch with a soft threshold on age.

**Cut** — Start from a pale discontinuity in `wingscale`. Let a few roots exist before the first frame. Make two independently growing fans meet on the hit, then slow the last fine tips. Carry their warm interference color into `rings`.

**Check** — A row of equally tall isolated plants breaks the scale illusion. Overlap roots below the surface, vary birth times and soften one depth layer. Check for glow leaking ahead of the developing tips.

**Variation** — Grow several branches inward from opposite sides of a narrow fissure, leaving a clear pocket between them.

## rings

**Build** — Describe a draining film by a scalar thickness field. Bend its coordinates around several unequal elliptical eddies with alternating rotation. Start with radii of 0.15–0.25. Stretch finer noise along the lamellae. Combine coarse thickness and fine striations into one phase, then evaluate three cosines with different frequencies, roughly 3.75, 4.4 and 5.79. Use their values to mix muted dyes. Add a slightly offset, softer fold behind the rim.

**Cut** — Inherit the warm edge of `bloom`. Let two thickness contours approach at different speeds. Put the tightest fold on the hit. Leave a widening dark band for the earliest stage of `reaction`.

**Check** — If bands slide like a colored overlay, temporarily display thickness in gray. The actual bends should move. If the image resembles another spiral shot, flatten the main fold and suppress secondary curls.

**Variation** — Drain the film toward a single off-center saddle. Restrict the palette to pearl and cool iron with only one warm return.

## reaction

**Build** — Store three fields per pixel for arrival time, pigment and developed color. Bias arrival along a curved seam. Add unequal broad perturbations and a few fine channels. Rotate the gradient of a smooth potential by 90 degrees to obtain a circulating velocity. Trace each pixel backward through that field and resample all three values together. Apply a small blur each substep. Let developed color approach a smooth arrival threshold by roughly 40–46 percent of the remaining positive difference per step. Sample the result through two different refractive mappings on either side of the meniscus.

**Cut** — Enter on the last amber fold of `rings`. Let the first narrow finger lead. Align the moment the front divides around a pocket with the hit, then allow slower local development to fill it. Preserve a dark red channel into `capillary`.

**Check** — A straight wipe means arrival times lack structure. A flat red field means pigment differences have vanished. Inspect both channels separately, then retain some undeveloped pockets after contact.

**Variation** — Bring two fronts together at a slant so an undyed island persists between them.

## track

**Build** — Draw translucent blue tissue with offset bright and dark bands around the same boundary. Read the unmarked image in grayscale. Within two or three search windows, subtract Gaussian blurs with standard deviations near 0.006 and 0.016. Weight the response toward each window center. Select a peak and refine its position using the intensity centroid of support above 39 percent of peak response in a small neighborhood. Triangulate visible points with a few offscreen neighbors. Keep short, relevant edges. Draw muted open corners, a restrained cross and a coordinate tied to the measured point.

**Cut** — Pick up an isolated spot from `lamina`. Hold one target while the second changes. Land the new lock on the hit. Follow the departing dashed line into a real filament in `chamber`.

**Check** — Toggle markers off and on. Each cross should identify a feature. Apply the same optical distortion to annotations and image. Shorten decimal precision if it implies accuracy the simulation cannot support.

**Variation** — Follow a pair over several sections and display the change in separation in pixels.

## echo

**Build** — Reuse the density and channel fields from `capillary`. Sample them along oblique rays around an offscreen center. Quantize the angle to roughly 668 elements per radian and depth to 587 samples per unit. Add depth-dependent attenuation and faint interference aligned with the rays. For one active direction, average 25 nearby profiles over a total angle of 0.046 radians. Smooth the result and find peaks in two separated depth windows. Mark their positions on the ray. Compute the distance from their depth difference using a clearly simulated scale.

**Cut** — Align the receiving arc to a vessel in `passage`. Step through several angles, for example 0.30, 0.26, 0.19 and 0.15 radians. Let the third acquisition land on the hit. Leave on a double return that becomes a layered sheath in `apex`.

**Check** — Verify that the sample gate, material depth and marks update together. Omit an unsupported reading if a peak disappears. Keep inactive graduations dim.

**Variation** — Hold the ray fixed and change only the section depth to reveal a closing pocket.

## vernier

**Build** — Convert the image to angle and radius about a center below the frame. Rotate the paper, printed numerals and grid together. Space minor divisions around 0.020 radians apart. Generate a radial trace from a slow oscillation, smaller harmonics and a short opposing pair of impulses. Evaluate that same function at the current paper angle under the pen. Mask the record beyond this point. Construct the tapered arm backward from the tip and cast a soft offset shadow onto the paper.

**Cut** — Continue a thin streamline from `current` into the ink. Let the paper creep under the tip, seat the first downward excursion on the hit and allow a smaller rebound. Match the chart divisions to a row of cells in `lamina`.

**Check** — Inspect the contact at full size on adjacent frames. A gap or line ahead of the arm usually means the ink and tip use different angles or clocks.

**Variation** — Keep the scale cropped tightly and record a single damped oscillation following an otherwise quiet interval.

## strobe

**Build** — Reserve this plate for an explicit request for flashing mechanical exposure. Model a fixed drum with a radius near 2.03 and place a second groove about 0.28 inside its lip. Draw fine, curved etched lines in drum coordinates. Control sector position, admitted width and grazing reflection separately for each exposure. The sample mechanism makes seven contacts over 25 source frames, with an extra exposure on the third. The metal and its grooves stay registered.

**Cut** — Carry a rib from `wingscale` into the fixed groove. If the brief allows, put the longest mechanical dwell on the hit. Preserve discrete stops and release into a quiet field before `bloom`. Review rapid brightness changes and flag their timestamps.

**Check** — If the drum looks like a sliding flare, switch off reflections and inspect the aperture silhouette. Avoid adding white frames. If the time available collapses distinct contacts, choose a different action.

**Variation** — For a nonflashing instrument insert, choose `vernier` or build a single slow mechanical closure with steady lighting.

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

# Two shots without the repository

Save the following code as `render_study.py`. With Python 3.10+, NumPy, Pillow 9.2+ and FFmpeg on PATH, run `python render_study.py pair.mp4`. No source media is required. This example demonstrates a physical match cut, not a complete commission. Use the recipes above to design additional scenes. For manual timing use a JSON plan as shown earlier and pass `--plan revised.json`. Optionally supply a local audio file with that plan. The sample reads timing and intentionally ignores scene names, type and effects.

```python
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
```

## License

```text
MIT License

Copyright (c) 2026 matin-lauds

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
