# One Time or Many

!!! dead-end "Dead end"
    An earlier model let each body's region keep its own time, with nothing to make the times agree where regions meet. Light past a moving Jupiter was then turned a fifth of a second of arc too far. It is kept for its lesson: regions must share one time, or meet only where their times agree. A third way was found later. The regions keep their own times, and light crossing between them carries general relativity's time across. With that, and with the flow's corrections, the light comes within a microarcsecond of general relativity's.

[What Makes a Seam](../seams/conditions.md#the-rule-away-from-seams) found that a boundary between two ways of setting clocks works only where the two times
agree, once bodies move, as long as whatever crosses it carries the flow's own time across. An earlier model, the *carried flow*, ran into exactly this before that was understood.

In the carried flow each body's region has its own flow, minus the slope of its own potential, $\mathbf u = -\nabla S_k$,
and that potential sets the region's time, $T - S_k/c^2$. Nothing made the potentials agree where two regions
meet, so the time jumped at the seam by $\Delta S/c^2$. Light going into a region and out again picks up a delay
that varies across the beam, and is turned by it, to first order in $u/c$:

$$
\delta\theta \approx \frac{1}{c}\,\frac{\partial}{\partial b}\Big[\Delta S(\text{out}) - \Delta S(\text{in})\Big]
$$

For a jump that is the same all over the seam, a jump across the ray cancels going in and coming out, and one along it
doesn't. Light past a moving Jupiter showed
it on a huge scale:

| Light past a moving Jupiter: how far each model is from general relativity (µas) | Passing at 1 Jupiter radius | At 10 Jupiter radii |
| --- | --- | --- |
| One potential, space curved | 0.4 | 0.1 |
| The carried flow, flat space | 200,000 | 180,000 |

*In this table, µas stands for microarcseconds. A microarcsecond is a millionth of an arcsecond.*

That is a fifth of a second of arc, where one potential is within half a millionth of one. The test is the one on [One Potential](../part3/one-potential.md): the angle between a ray passing close to Jupiter and one passing 100 Jupiter radii out, with each ray 0.6 AU either side of Jupiter. The carried flow's figures are the same at three step sizes.

**What it taught.** A model's regions have to share one time, or meet only where their times agree. Part 3's one
potential does the first: one $S$ for the whole plane, so the time can't jump. [Seams](../seams/index.md) does the
second: a seam is where two bodies' $S$ are equal up to a constant, so the times agree all along it. There is also a
third way, found later.

## Carrying one time across

In the third way the regions keep their own times, and the time still jumps at the seam. But light crossing the
seam carries general relativity's time across, not the time of the region it leaves. General relativity's
description of moving bodies has a time that every region shares, and for bodies at rest it is the static time. The
light keeps its place, its moment in that time, and its energy and momentum as general relativity describes them.
Only the way they are written changes, from one region's time to the other's.
[A White Body Beside a Black Body](../seams/white-and-black.md#in-motion) sets out the rule.

Light past the moving Jupiter was run again with this rule. Here the carried flow is corrected. In each region it is
general relativity's own description of the moving bodies, to the first order beyond Newton, with its time changed to
the time kept by clocks falling with that region's space. Anything left then comes from the crossing, from the step,
or from a small error in how the flow carries the other body's tide:

| Light past a moving Jupiter, the carried flow corrected: how far from general relativity (µas) | Passing at 1 Jupiter radius | At 10 Jupiter radii |
| --- | --- | --- |
| Each region's own time carried across | 200,202 | 182,219 |
| General relativity's time carried across | 0.65 | 0.54 |
| General relativity's time carried across, with Jupiter on an ellipse | 0.64 | 0.53 |

*(The test is the same as above, with rays 0.6 AU either side of Jupiter. They cross the seam about 0.5 AU from Jupiter,
on the way in and on the way out. The rays are stepped by the midpoint rule, each step a thousandth of the distance
to the nearest body for the first row and half that for the other two. Halving the step changes the first row by
less than a microarcsecond, and the other two by at most 0.14 µas.)*

With each region's own time carried across, the corrected flow is off by the same fifth of a second of arc as the
flat one, so the corrections do nothing for the seam. With general relativity's time carried across, it comes within
a microarcsecond of general relativity, as one potential does. It does as well with Jupiter on an ellipse of
eccentricity 0.5, passing its closest point to the Sun and moving 1.22 times as fast as on its circle.

The corrections are still needed. Without them, and with Jupiter on the ellipse, the carried flow with space curved
is 36 µas off at 1 Jupiter radius even with general relativity's time carried across. That is more than the 10 µas
the radio telescopes measured to. So the new rule mends the seam, and the corrections do the rest.

## A white body beside a black body

There is one case where the times cannot be made to agree: [a white body beside a black
body](../seams/white-and-black.md). At rest it does no harm, because the time that general relativity uses for bodies at rest can be carried
across the seam in place of the flow's time. By the argument on this page, carrying each region's own time across
should fail once the bodies move, and it does. With the two bodies going round each other, light crossing their
seam ends hundreds of kilometres from general relativity's. Carrying general relativity's time across works, as it
does at rest, and the light is then as near general relativity's as for two black bodies
([A White Body Beside a Black Body](../seams/white-and-black.md#in-motion)).

*The code: engine/carried.py; studies/light_two_rays.py; studies/eccentric_light.py (the carried flow corrected; the
first row of the table above run as eccentric_light.py 0.6 0.002, the ray length in AU and the step, and the other
two as eccentric_light.py 0.6 0.001 with EL_CASES set to 'corrected, one clock'); engine/metric.py's crossClock (the
crossing that carries general relativity's time).*
