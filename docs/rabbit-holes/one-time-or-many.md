# One Time or Many

!!! dead-end "Dead end"
    An earlier model let each body's region keep its own time, with nothing to make the times agree where regions meet. Light past a moving Jupiter was then turned a fifth of a second of arc too far. It is kept for its lesson: regions must share one time, or meet only where their times agree.

[What Makes a Seam](../seams/conditions.md#the-rule-away-from-seams) found that a boundary between two ways of setting clocks works only where the two times
agree, once bodies move. An earlier model, the *carried flow*, ran into exactly this before that was understood.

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
second: a seam is where two bodies' $S$ are equal up to a constant, so the times agree all along it.

There is one case where the times cannot be made to agree: [a white body beside a black
body](../seams/white-and-black.md). At rest it does no harm, because the time that general relativity uses for bodies at rest can be carried
across the seam in place of the flow's time.
By the argument on this page it should fail once the bodies move, and that has not been run.

*The code: engine/carried.py; studies/light_two_rays.py.*
