# What a Seam Means

!!! abstract "Key points"
    - Read as a flow of space, a seam between two black bodies is a sheet where space appears. The amount depends on where the seam is put, and nothing measurable depends on it.
    - No conservation law is broken at a seam.
    - A seam is a fold in the flow's time, where the model hands over from one body's observers to the other's.
    - The geometry of seams is well known in mathematics under other names. Its use for a flow of space round several bodies was not found elsewhere.

## Space made at the seam

Between two black bodies, the flow runs away from the seam on both sides. So, read as a flow of space, the seam is a
sheet where space appears. How much? Round two solar masses 200,000 km apart, at rest, in flat space, with the flow
turned round the line through the bodies into three dimensions:

| | Within a sphere of radius | Space made at the seam (m³/s) | Space lost through the volume (m³/s) | The seam's share |
| --- | --- | --- | --- | --- |
| two solar masses, $D$ = 200,000 km | 0.6 $D$ | 1.5 × 10²³ | 3.8 × 10²³ | 40% |
| | 1 $D$ | 3.2 × 10²³ | 1.0 × 10²⁴ | 32% |
| | 10 $D$ | 3.7 × 10²⁴ | 2.9 × 10²⁵ | 13% |
| the Sun and the Earth | 1 AU | 2.1 × 10²⁵ | 1.1 × 10²⁸ | 0.2% |

Space is lost through the volume because the flow converges everywhere: even round a single body, space flowing in
squeezes together, $\nabla\cdot\mathbf u = -\tfrac32|\mathbf u|/r$, and the body, a point, takes in none of it. So
space was never conserved in the model, seam or no seam. The seam adds a source to a flow that already has sinks
everywhere.

But the amount isn't a property of anything measurable. Three things show it.

- **It changes when the seam is moved.** Changing the seam's constant a little changes what the seam makes within
  one $D$ from 3.24 to 3.05 × 10²³ m³/s, by 6%, and no path changes by more than tens of metres.
- **A different family of observers gives even a single body a seam**, with space appearing on it
  ([What Makes a Seam](conditions.md#in-other-frames-of-reference)).
- **Some seams make none.** Between a white body and a black body, space flows straight through the seam
  ([A White Body Beside a Black Body](white-and-black.md)). Between two white bodies space runs into the seam and
  disappears. General relativity's paths are the same for all three pairs.

Nothing that light or matter does can tell how much space a seam makes, or whether it makes any.

[What Is Kept for Space](../appendix-b/space-conservation.md) takes this further, treating the flow as a fluid and
asking what is kept. Two of its results belong here. Away from a seam, space is lost through every cubic metre, at a
rate that Einstein's equations tie to the curvature of space. And a density can be given to space that makes every
balance close, but for unequal bodies it cannot be made to agree on the two sides of the seam. Both say the same
thing as this page: the flow's account of how much space there is belongs to the description, not to the world.
[Two Flows at Once](../appendix-b/superposition.md) then asks what happens if both bodies' flows are kept
everywhere, and finds that no space is made at the seam at all.

## No conservation law broken

What crosses the seam keeps its energy, to the arithmetic's precision, and follows general relativity's path. Nothing
is created or lost that a measurement could find. The space made at the seam is in the flow's bookkeeping, not in
the world.

## A fold in time

What the seam is, then, is a fold in the flow's time. The flow's moments, its surfaces of constant $T = t + S/c^2$, take
$S$ from one body on one side of the seam and from the other on the other side, so each moment has a crease along the
seam:

![Space across, time up. Two bodies are still, so their world lines are vertical. The flow's moments, surfaces of constant T, are drawn as curves across: each rises towards each body, and dips to a sharp crease at the seam, half way between, where it switches from one body's S to the other's](../part2/images/seamfold.svg)

*Space across, time up. The flow's moments rise towards each body and dip to a sharp crease at the seam, where the time switches from one body's to the other's.*

The spacetime itself is smooth at the seam: nothing there is different from anywhere else. Only the way the clocks are
set has a crease in it. The flow is the motion of the observers who set those clocks, two families of them, one falling
towards each body, and at the seam the model hands over from one family to the other. Seen as space, that handover
looks like space appearing. Seen as clocks, it is a change of reference clock, and the crossing rule is what that
change does to a moving thing's momentum.

Between a white body and a black body the fold becomes a step. The two families' clocks cannot be set to agree
along the seam, so each moment has a small jump there as well as a crease. The spacetime is still smooth, and what
crosses still follows general relativity's path.

This answers the question the [Hollow Sphere](../part2/hollow-sphere.md) left open, of where the space at such a
boundary comes from or goes: it is the flow's account of a change of observers, and it has no effect that could be
measured.

## Seams elsewhere

The seam's geometry is familiar in several fields, under other names. [References](../appendix-c/references.md) has
the sources.

- **The cut locus.** Each body's $S$ is a kind of distance from that body. The places that two different shortest
  routes from one point reach at the same distance are that point's cut locus. The tail behind an enclosed body is
  the cut locus of the other body.
- **Weighted Voronoi diagrams.** Dividing space into the regions nearest each of several points gives a Voronoi
  diagram. Adding a constant to one point's distances moves the boundaries, and a region vanishes once its constant
  is large enough. A seam moved by its constant is this construction, with $S$ as the distance.
- **Solutions with creases.** The equation that the flow's $S$ obeys has no smooth solution where its paths cross.
  The standard way to pick one solution is the rule the model uses: take the smaller $S$.
- **Streams that cross in cosmology.** Matter moved by a flow with a potential runs into the same difficulty when
  its streams cross, and the model that repairs it has the same geometry as a seam moved by a constant.
- **Flowing-space pictures of gravity.** The river model and its relatives treat a single body, so they have no
  seam. General relativity done on a computer knows that coordinates carried by free-falling observers fail where
  the observers' paths cross ([Prior Work](../appendix-c/prior-work.md)).

The mathematics is standard. Its use here, for a flow of space round several bodies with a rule for crossing, was
not found in that literature.

## What is still open

- **The corrected flow with moving bodies and a moved seam.** For bodies at rest, the correction that keeps clocks
  slowed only by their speed lets the seam be put anywhere ([Where a Seam Can Be](where.md#with-the-flow-corrected)).
  Model 3.3 has the same correction for moving bodies, but only with the simulation's own seam.
- **A fast mass across the seam with the corrected flow.** The correction takes a mass at 3,000 km/s to within about
  130 m of general relativity's path on one side of the seam, but about 400 m is left when it crosses
  ([The Flow Corrected](../part2/corrected-flow.md#the-test)). The seam there is still placed where the uncorrected flows agree,
  and whether that is the cause has not been checked.
- **The tail for more than two bodies, and for a white body.** The tail is in the simulation's exact flow for two
  bodies. It is not in the flow built from tables, and it has been tested with two black bodies only.
- **A white body and a black body in motion.** Their seam's clocks disagree, which is harmless at rest and should
  not be once they move.
- **The orbit round a white body and a black body.** Its run has not converged.
- **Bodies moving through space that is at rest far away.** Their seams are too tangled for the simulation to map.

!!! example "Going further"
    - [One Time or Many](../appendix-b/one-time-or-many.md): what goes wrong at a moving seam when the two sides' times disagree.
    - [Prior Work](../appendix-c/prior-work.md): what is known about folds like this in general relativity.
    - [References](../appendix-c/references.md): the sources on the cut locus, weighted Voronoi diagrams and crossing streams.

*The code: studies/seam_space.py (space made at the seam).*
