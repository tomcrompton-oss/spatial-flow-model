# Seams

!!! abstract "Key points"
    - A flow with no swirl round two bodies must have a seam between their regions.
    - With the crossing rule, light that crosses a seam follows general relativity's path as closely as light that does not.
    - A seam is a fold in how the flow's time is kept. Moving it changes nothing that can be measured.

[Potential Flow](potential-flow.md) gave each body a region of its own, and a seam where the regions meet. Across the
seam the flow's direction jumps, and something crossing it changes reference frame, as at the
[Hollow Sphere](hollow-sphere.md)'s boundaries. This page looks at seams closely: why there has to be one, where it
is, what happens to paths that cross it, and what it means. [More on Seams](../appendix-b/more-on-seams.md) has the
further tests.

!!! note "Reader's note"
    This is conceptually the hardest part of the whole flow model. Everywhere else, flowing space can be
    pictured directly: space moves, and things move with it or through it. At a seam the picture has to give way to
    something less intuitive, the choice of whose clocks set the time. It is also the part that matters most for what
    the model says about the real world. If space really flows, a seam would be a place where space is created; this
    page finds instead that a seam is a feature of how the clocks are set, with no effect that any measurement could
    find. That shapes how the rest of the model should be read: the flow is a faithful way of describing gravity, but
    not every feature of it is a physical thing. It is worth taking this page slowly, and coming back to it.

Some of the comparisons here use the curved space of [Curved Space](curved-space.md). With it, for light, the model *is* general
relativity to the first order beyond Newton, only with its clocks set differently, so a path's shape in space should
be general relativity's to that order, seam or no seam. That makes it the sharpest test of what a seam does to a path.

## Why there is a seam

Round a single body, space flows down the paths of things falling from rest far away, and every point is on exactly
one such path. Round two bodies, every point is on two: one that ends at the left body, and one that ends at the right,
each falling in the pull of both.

![Left: two families of paths of things falling from rest far away, in the pull of two equal bodies. Blue paths end at the left body, red ones at the right body, and they cross everywhere; at a point P, one blue and one red path pass through, pointing in different directions. Right: the flow following one path at each point. Each body's region is filled by the paths into it, and a dashed seam runs up between the bodies, where the flow switches from one family to the other; between the bodies the flow leaves the seam on both sides](images/seamwhy.svg)

*Left, the paths of things falling from rest far away into each of two bodies: they cross everywhere. Right, the flow follows one path at each point, and a seam runs where it switches from one family to the other.*

The flow can only go one way at a point, so it has to pick one. Each body's path has its own $S$, the flow's speed
added up along the path from that body out to the point; it grows with distance from the body. The flow takes the
path with the smaller $S$. That keeps each body in a region of its own, filled by the paths that run into it, and the
seam is where the choice changes.

There is no way round it. On the line between two equal bodies, the flow must run towards the left body near the left
body, and towards the right body near the right. By symmetry it can't turn sideways on that line, and it can't slow to
a stop, because its speed has to be the escape speed, $\sqrt{2GM_1/r_1 + 2GM_2/r_2}$, which is never zero. So
somewhere it must reverse, all at once. A flow with no swirl and the right speed round two bodies has a seam.

## Where the seam is

Along the line through two equal bodies, each body's $S$ rises away from it. The flow's $S$ is the smaller of the two,
which makes a ridge where they cross, and the flow runs down $S$, away from the ridge on both sides:

![S along the line through two equal bodies. The left body's S rises from zero at the left body; the right body's S rises from zero at the right body. The flow's S, a thick line, is the smaller of the two: it rises from each body and peaks where they cross, half way between, which is the seam. A copy of the right body's S raised by a constant a crosses the left body's further to the right: the seam moved. Arrows below show the flow running down S, away from the seam on both sides](images/seamprofile.svg)

*S along the line through two equal bodies. The flow's S (thick) is the smaller of the two bodies' own, and the seam is where they cross. Raising one by a constant moves the seam.*

The seam is where the two bodies' $S$ are equal. In the simulation, one body's $S$ carries a constant, chosen so that the
seam passes through the point between the bodies where their pulls cancel and $g = 0$.

- **Two equal bodies:** the plane half way between them.
- **Unequal bodies:** a curve round the lighter body, through the point where $g = 0$. For the Sun and the Earth, it
  is a bowl round the Earth about 260,000 km out on the Sun's side, opening away from the Sun; it crosses the Moon's
  orbit, as [Curved Space](curved-space.md) shows.
- **Three or more bodies:** a seam between each pair, meeting where all the pulls cancel, as
  [Multiple Bodies](multiple-bodies.md) shows.

Nothing in the flow requires that constant. Any other constant gives a flow with no swirl and the right speed, with
the seam in a different place. Moving the seam 23,000 km changes each path by only tens of metres in a million
kilometres. [More on Seams](../appendix-b/more-on-seams.md#somewhere-else) shows the runs.

The seam can be moved much further than that. Taken far enough towards one body, it closes into an egg-shaped curve
round that body, and the curve can be made as small as you like: there is no smallest region that a body must keep.
A closed seam comes with a second seam, a *tail* that runs along the line through the bodies, behind the enclosed
body, where the other body's flow meets itself. [More on Seams](../appendix-b/more-on-seams.md#how-far-can-it-be-moved)
draws these and tests them.

## Crossing the seam

Something crossing the seam changes reference frame, as at the hollow sphere's boundaries. The seam is at rest and
doesn't change with time, so the crosser's energy should be the same on both sides; and nothing changes along the
seam, so its momentum along the seam should be too. The simulation keeps both, and that fixes its momentum across the
seam.

![Two panels, each a dashed seam with region 0 on the left and region 1 on the right; faint arrows show the flow running away from the seam on both sides, at the same speed and with the same part along it. A path crosses the seam. Left, with the rule: the path goes straight on; before the seam, its velocity v (red) is the flow u (blue) plus its velocity through space w (green); after it, v is the same, and w has changed by the jump in the flow. Right, without the rule: w is kept, so v jumps by the jump in the flow, and the path kinks away from general relativity's path (dashed)](images/seamrule.svg)

*A path crossing a seam. Left, with the rule, its velocity v is kept and the path goes straight on. Right, without the rule, its velocity through space w is kept, and the path kinks.*



To the first order, this keeps the crosser's velocity $\mathbf v$ as a distant observer sees it, in two steps.

1. **Its speed.** The crosser's energy is its kinetic energy plus its potential energy, $\tfrac12|\mathbf v|^2 - \tfrac12|\mathbf u|^2$, since the potential is $-\tfrac12|\mathbf u|^2$. The flow's speed is the same on both sides of the seam, so keeping the energy keeps the size of $\mathbf v$.
2. **Its direction.** The flow's part along the seam is the same on both sides too, so keeping the momentum along the seam keeps the part of $\mathbf v$ along it.

With its size and its part along the seam both kept, $\mathbf v$ is unchanged, and the path goes straight on. What changes is the crosser's velocity
*through space*, $\mathbf w = \mathbf v - \mathbf u$: it changes by the jump in the flow, because the space it is in
has changed. That is the hollow sphere's rule: keep the velocity relative to the boundary.

Its clock carries on too. The flow's time on each side is $T = t + S/c^2$, with that side's $S$, and on the seam the
two are equal, so the crosser carries the same moment across.

### Paths crossing

Two solar masses 200,000 km apart, at rest, so that the flow at the seam is 0.8% of the speed of light and any kink at
the seam would be large. Light crosses at several places and angles, and particles at 3,000 km per second, each
against general relativity from the same start:

<iframe src="../../viewer/index.html?player&run=../runs/seams/crossing.full.json" width="100%" height="560" loading="lazy" title="Light crossing the seam"></iframe>

*Light crossing the seam: the model, space curved (solid), and general relativity (dashed), over the flow and its seam,
across the middle (blue), at 45° to the seam (orange), close to a body (green) and well clear of both (purple). The
model's paths lie on general relativity's. (The particles are in the player under [Without the rule](../appendix-b/more-on-seams.md#without-the-rule).)*
[Open full screen](../../viewer/index.html?run=../runs/seams/crossing.full.json){ target=_blank }

| Path | Furthest from general relativity's path | Its turn at the seam |
| --- | --- | --- |
| light across the middle, 30,000 km off the line | 32 m | 9 × 10⁻⁸ rad |
| light across, 100,000 km off | 9 m | 1.2 × 10⁻⁷ rad |
| light across, 300,000 km off | 3 m | 3 × 10⁻⁸ rad |
| light at 45° to the seam | 81 m | 9 × 10⁻⁸ rad |
| light crossing close to a body | 15 m | 1.3 × 10⁻⁷ rad |
| light along the seam, 1,000 km beside it (never crossing) | 34 m | |
| a particle at 3,000 km/s, across | 19 km | 5.5 × 10⁻⁵ rad |
| a particle at 3,000 km/s, never crossing | 8.7 km | |

For light, a path that crosses the seam follows general relativity as closely as one that never does, to a few parts in
10⁸, and its turn at the seam is no bigger than an ordinary step's. For the particles, the kilometres are not the seam's: a mass moving between two bodies needs one further small
correction to the flow, which is left out here. The one that crosses
is within a few times the one that doesn't.

Two more tests are in [More on Seams](../appendix-b/more-on-seams.md). An orbit round both bodies crosses the seam 27
times, and its energy changes no more at a crossing than at any other step. And without the crossing rule, paths
kink at the seam: light by up to a hundredth of a radian, and a slow particle by 18°.

## What makes a seam

So the seam can be moved. What can't change? Each body's region has its own time, $T = t + S_k/c^2$ with its own $S$,
and something crossing carries its moment across. Three conditions follow.

- **The two times must agree on it.** That makes it a curve where $S_0 - S_1$ is constant, like the seams drawn
  above for different constants. A circle round one body is not one of them: the two times would differ along it.
- **The rule must use the direction in which the two times differ**, the direction of the flow's jump, which is
  across the curves where $S_0 - S_1$ is constant. On a seam that is the seam's own direction across; on any other
  boundary it isn't.
- **Each body must be in its own region.** The flow on each side comes from its own body's paths, so the seam never
  reaches either body. It may run between them, or close round one of them. Taking the smaller $S$ does this; taking the larger would need each
  body's paths on the far side of the other body, where they don't go. It also makes the seam a place space flows
  away from, never into, so nothing carried by its space is carried into it.

The rule is not special to seams. It works on any boundary between two ways of setting clocks, under the same three
conditions. And a seam belongs to the observers who set the clocks, not to the bodies: observers arriving from one
direction give even a single body a seam. [More on Seams](../appendix-b/more-on-seams.md#the-rule-away-from-seams) shows
both.

## What a seam means

### Space made at the seam

Between two bodies, the flow runs away from the seam on both sides. So, read as a flow of space, the seam is a sheet
where space appears. How much? Round two solar masses 200,000 km apart, at rest, in flat space, with the flow turned
round the line through the bodies into three dimensions:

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

But the amount isn't a property of anything measurable. Moving the seam (by changing its constant) changes
what it makes within one $D$ from 3.24 to 3.05 × 10²³ m³/s, by 6%, and no path changes by more than those tens of metres. A different family of
observers gives even a single body a seam, with space appearing on it ([More on Seams](../appendix-b/more-on-seams.md#in-other-frames-of-reference)). Nothing that light or matter does can tell how
much space a seam makes, or whether it makes any.

### No conservation law broken

What crosses the seam keeps its energy, to the arithmetic's precision, and follows general relativity's path. Nothing
is created or lost that a measurement could find. The space made at the seam is in the flow's bookkeeping, not in
the world.

### A fold in time

What the seam is, then, is a fold in the flow's time. The flow's moments, its surfaces of constant $T = t + S/c^2$, take
$S$ from one body on one side of the seam and from the other on the other side, so each moment has a crease along the
seam:

![Space across, time up. Two bodies are still, so their world lines are vertical. The flow's moments, surfaces of constant T, are drawn as curves across: each rises towards each body, and dips to a sharp crease at the seam, half way between, where it switches from one body's S to the other's](images/seamfold.svg)

*Space across, time up. The flow's moments rise towards each body and dip to a sharp crease at the seam, where the time switches from one body's to the other's.*

The spacetime itself is smooth at the seam: nothing there is different from anywhere else. Only the way the clocks are
set has a crease in it. The flow is the motion of the observers who set those clocks, two families of them, one falling
towards each body, and at the seam the model hands over from one family to the other. Seen as space, that handover
looks like space appearing; seen as clocks, it is a change of reference clock, and the crossing rule is what that
change does to a moving thing's momentum.

This answers the question the [Hollow Sphere](hollow-sphere.md) left open, of where the space at such a boundary comes
from or goes: it is the flow's account of a change of observers, and it has no effect that could be measured.

## In brief

| Question | Answer |
| --- | --- |
| Why is there a seam? | Every point is on two paths of things falling from rest far away, one into each body; the flow must follow one, and can't turn round smoothly between the bodies |
| Where is it? | Where the two bodies' $S$ are equal, up to a constant; the simulation's constant puts it through the point where $g = 0$ |
| Could it be elsewhere? | Yes: any constant works, and moving it 23,000 km changes each path by tens of metres in a million kilometres |
| How far can it be moved? | Until it closes round one body, at any size down to nothing. A closed seam has a tail behind its body, a second seam with the same crossing rule. Light passing the enclosed body then differs from general relativity by about a kilometre in 1.4 million for two equal bodies |
| What happens crossing it? | The crosser keeps its energy and its momentum along the seam, which to first order keeps its velocity; paths match general relativity's to a few parts in 10⁸ |
| Without the rule? | Paths kink, light by up to 10⁻², particles by up to 0.3 rad |
| What makes a seam? | The two times must agree on it, the rule must use the direction of the flow's jump, and each body must stay in its own region |
| Only at seams? | No: the rule works on any boundary between two ways of setting clocks, under the same conditions |
| In other frames? | It moves with bodies that carry their space; observers arriving from one direction put seams elsewhere, even round one body |
| What is it? | A fold in the flow's time, where it hands over from one body's observers to the other's; the space it appears to make is bookkeeping, and no conservation law is broken |

*The code: studies/seam_crossing.py (paths crossing), studies/seam_smallest.py (how far the seam can be moved),
studies/seam_space.py (space made at the seam),
studies/seam_players.py (the players on this page).*

!!! example "Going further"
    - [More on Seams](../appendix-b/more-on-seams.md): the further tests behind this page.
    - [One Time or Many](../appendix-b/one-time-or-many.md): what goes wrong at a moving seam when the two sides' times disagree.
    - [Prior Work](../appendix-c/prior-work.md): what is known about folds like this in general relativity.
