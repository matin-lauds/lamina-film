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
