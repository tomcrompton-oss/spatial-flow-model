# What Makes a Seam

!!! abstract "Key points"
    - A seam is a boundary between two ways of setting clocks, and the crossing rule is what a change of clocks does to a moving thing.
    - The rule must use the direction of the flow's jump. Each body must stay in its own region.
    - Once bodies move, the two regions' times must also agree on the seam, unless whatever crosses it carries general relativity's time across.
    - A seam belongs to the observers who set the clocks, not to the bodies. Observers arriving from one direction give even a single body a seam.

Two parts of this page use moving bodies, which the main text reaches in [Part 3](../part3/dynamic-models.md). They
are here because they show what a seam is, and they can be left until Part 3 has been read.

## The conditions

The seam can be moved. What can't change? Each body's region has its own time, $T = t + S_k/c^2$ with its own $S$,
and something crossing carries its moment across. Three conditions follow.

- **The two times must agree on it.** That makes it a curve where $S_0 - S_1$ is constant, like the seams drawn
  on [Where a Seam Can Be](where.md) for different constants. A circle round one body is not one of them: the two
  times would differ along it.
- **The rule must use the direction in which the two times differ**, the direction of the flow's jump, which is
  across the curves where $S_0 - S_1$ is constant. On a seam that is the seam's own direction across. On any other
  boundary it isn't.
- **Each body must be in its own region.** The flow on each side comes from its own body's paths, so the seam never
  reaches either body. It may run between them, or close round one of them. Taking the smaller $S$ does this. Taking
  the larger would need each body's paths on the far side of the other body, where they don't go. It also makes the
  seam a place space flows away from, never into, so nothing carried by its space is carried into it.

How firm is each one?

- **The first matters only when something changes with time, and then only for the simulation's usual rule.** With
  bodies at rest, a boundary where the two times disagree still works, as the next part shows, provided the crosser
  carries the static time $t$ across and not the flow's time. The static time is the time that general relativity uses for bodies at rest. A white body beside a black body has exactly such a seam, and no choice of seam removes the
  disagreement ([A White Body Beside a Black Body](white-and-black.md)). With bodies that move there is no static
  time. But general relativity's description of moving bodies has a time of its own, and carrying that across works
  in the same way ([A White Body Beside a Black Body](white-and-black.md#in-motion)). Only the simulation's usual
  rule, which carries the flow's time across, needs the times to agree once bodies move.
- **The second always matters.** Every test on this page and the last fails without it.
- **The third is a matter of accuracy, not of principle.** A seam can be closed round a body at any size, and only
  the limit, where the region vanishes, breaks the condition. That limit has been run
  ([Where a Seam Can Be](where.md#the-limit)). With general relativity written exactly in the flow's time nothing
  goes wrong in it. In Part 2's model, paths past a body with no region of its own are less accurate.

## The rule away from seams

The crossing rule isn't special to seams. It is what happens to a particle's momentum when the clock it is timed by changes, and
it works on any boundary between two ways of setting clocks. To test this, the simulation joins two: the model's flow
round one body inside a boundary, and general relativity's own coordinates outside it. With the body at rest, light
crossing either way matches general relativity all the way, if the rule uses the direction of the jump:

| Boundary, the body at rest | The rule, across the jump | The rule, across the boundary |
| --- | --- | --- |
| a circle round the body (the two times agree, up to a constant) | 8–26 m | the same |
| a straight line beside it (they don't) | 4 m | 2,500 km, kinks of 4.6 × 10⁻³ rad |

With the body at rest, nothing depends on time, so even a boundary where the times disagree works. With the body
moving, it doesn't. Here a body moves at a tenth of the speed of light, its flow carried with it. Inside, the time is
the model's, and outside, general relativity's. Light passes it, crossing a boundary that moves with the body:

<iframe src="../../viewer/index.html?player&run=../runs/seams/moving.full.json" width="100%" height="560" loading="lazy" title="Light past a moving body, crossing a boundary between two times"></iframe>

*Light passing a body moving up the page at 0.1 c (black): general relativity (dashed), crossing a boundary where the two
times agree (green), and crossing a circle where they don't (pink). Each boundary is drawn dotted where it is as the
light passes.*
[Open full screen](../../viewer/index.html?run=../runs/seams/moving.full.json){ target=_blank }

| Boundary, the body moving at 0.1 c | Light, furthest from general relativity | Its kink at the boundary |
| --- | --- | --- |
| where the two times agree | 0.7–2 km | 4 × 10⁻⁸ rad |
| a circle round the body | 58,000–67,000 km | 0.1 rad |
| a circle fixed in space | 77,000 km | 0.05–0.09 rad |

Where the times disagree, the light carries the wrong moment across, and meets the body where it isn't. Where they
agree, the light follows general relativity to a few millionths of its path. (The kilometre or so left is tens of
thousands of times smaller than the failures. It may be the next order, and wasn't chased.) An earlier model ran
into this at its own seams, with light past a moving Jupiter off by a fifth of a second of arc
([One Time or Many](../rabbit-holes/one-time-or-many.md)). With general relativity's time carried across instead of
the flow's, and that model's flow corrected, the light comes within a microarcsecond. The moving body on this page
has not been run that way.

## In other frames of reference

Is the seam always in the same place? It depends on what moves.

**The bodies and their space moving together.** This is how [Part 3](../part3/dynamic-models.md) moves bodies: each
carries its flow with it. Seen from a frame in which the pair moves at a steady velocity, the whole flow is the flow at
rest plus that velocity. Nothing changes but the frame, and the seam moves with the bodies, unchanged.

**The bodies moving through space that is at rest far away.** Now, in the bodies' frame, space streams past. The
observers whose paths the flow follows, falling from rest far away, now arrive from one direction rather than from
every direction. That is a different family of observers, a different way of setting clocks in the same spacetime, and
its seams are elsewhere. Even a single body has one.

![Left: one body with observers falling straight in from every direction, along straight lines; there is no seam. Right: one body with observers arriving from rest far away on the left, on parabolas that come round the body; blue ones come round above it and red ones below, and they meet on a dashed half-line running from the body directly away from where they came from: their seam](../part2/images/seamframes.svg)

*Left, observers falling straight in to one body: no seam. Right, observers arriving from rest far away on one side: they come round the body above and below, and meet on a seam behind it.*

For one body, observers arriving from rest far away along one direction travel on parabolas round it. With
$\hat{\mathbf n}$ pointing the way they come from, their $S$ is $2\sqrt{GM(r + \hat{\mathbf n}\cdot\mathbf x)}$, against the model's $2\sqrt{2GMr}$. Both give space the escape speed
everywhere, and both have no swirl. But for these observers, every point behind the body is passed by one that came
round above it and one that came round below, and the time switches from one to the other on the half-line behind the
body. Across it, the flow's sideways part reverses: a seam, round a single body.

<iframe src="../../viewer/index.html?player&run=../runs/seams/observers.full.json" width="100%" height="520" loading="lazy" title="Observers arriving from one side, round one body"></iframe>

*Observers arriving from rest far away on the left, on parabolas round one solar mass: coming round above it (blue) and
below it (orange). They cross on the half-line behind the body (pink, dashed), where the time switches from one family
to the other.*
[Open full screen](../../viewer/index.html?run=../runs/seams/observers.full.json){ target=_blank }

This is the same seam as [the tail of a closed seam](where.md#the-tail). Close to a body that sits in another body's
flow, that flow arrives from one side, and its tail is this half-line.

So a seam belongs to the observers chosen to set the clocks, not to the bodies. The model's single body has none only
because its observers fall straight in from every direction. (For two bodies with space streaming past, the observers'
paths cross many times, and the seams are too tangled for the simulation to map cleanly. All that can be said is that
they aren't the seam of the bodies at rest.)

*The code: studies/seam_rules.py (the rule away from seams), studies/seam_moving.py (a moving body),
studies/seam_frames.py (other observers), studies/seam_players.py (the players on this page),
studies/eccentric_light.py (the earlier model's light past Jupiter, with general relativity's time carried across).*
