# One Time or Many

!!! lookout "Lookout"
    Not a path, but a place to see the seams from. Each body's region keeps a time of its own, and this page is about seams where two regions' times disagree. An earlier model let them disagree at a moving seam, and light past Jupiter was turned a fifth of a second of arc too far. A white body beside a black body has such a seam even at rest. Both are put right in the same way: whatever crosses carries across a time that every region shares, general relativity's own.

!!! abstract "Key points"
    - Once bodies move, a boundary between two ways of setting clocks works only where the two times agree, if whatever crosses carries the flow's own time across. An earlier model, the carried flow, broke this.
    - General relativity's outside of a body at rest is the same whether space flows into it or out of it. So a white body beside a black body must give the same paths and times as two black bodies.
    - Between a white body and a black one, space flows through the seam, and the two regions' clocks disagree along it by milliseconds. No choice of seam makes them agree. With the crossing rule the paths are right, and the times are right once the static time is carried across.
    - Moving bodies also have a time that every region shares. Carried across, it brings light past a moving Jupiter within a microarcsecond of general relativity, and light across a moving white and black pair as near as for two black bodies.

## Where the times disagree

[Crossing a Seam](../seams/crossing.md#the-rule-in-general) found that what crosses a seam must carry a time that
both sides share. The simulation's usual rule carries the flow's own time across, which is shared only where the two
sides' times agree. With bodies at rest that doesn't matter, because nothing depends on time. Once bodies move, it
does. Here a body moves at a tenth of the speed of light, its flow carried with it. Inside a boundary the time is the
model's, and outside it is general relativity's. Light passes the body, crossing a boundary that moves with it:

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
thousands of times smaller than the failures. It may be the next order, and wasn't chased.)

An earlier model, the *carried flow*, ran into exactly this before it was understood. In the carried flow each body's
region has its own flow, minus the slope of its own potential, $\mathbf u = -\nabla S_k$, and that potential sets the
region's time, $T - S_k/c^2$. Nothing made the potentials agree where two regions meet, so the time jumped at the
seam by $\Delta S/c^2$. Light going into a region and out again picks up a delay that varies across the beam, and is
turned by it, to first order in $u/c$:

$$
\delta\theta \approx \frac{1}{c}\,\frac{\partial}{\partial b}\Big[\Delta S(\text{out}) - \Delta S(\text{in})\Big]
$$

For a jump that is the same all over the seam, a jump across the ray cancels going in and coming out, and one along it
doesn't. Light past a moving Jupiter showed it on a huge scale:

| Light past a moving Jupiter: how far each model is from general relativity (µas) | Passing at 1 Jupiter radius | At 10 Jupiter radii |
| --- | --- | --- |
| One potential, space curved | 1.0 | 0.4 |
| The carried flow, flat space | 200,000 | 180,000 |

*In this table, µas stands for microarcseconds. A microarcsecond is a millionth of an arcsecond.*

That is a fifth of a second of arc, where one potential is within a millionth of one. The test is the one on
[One Potential](../part3/one-potential.md): the angle between a ray passing close to Jupiter and one passing 100
Jupiter radii out, with each ray 0.6 AU either side of Jupiter. The carried flow's figures are the same at three step
sizes.

**What it taught.** A model's regions have to share one time, or meet only where their times agree. Part 3's one
potential does the first: one $S$ for the whole plane, so the time can't jump. [Seams](../seams/index.md) does the
second: a seam is where two bodies' $S$ are equal up to a constant, so the times agree all along it. There is also a
third way, found later, which the last part of this page describes.

## A white body beside a black body

So far both bodies have been *black*: space flows into them. [White Holes](../part1/white-holes.md) met the other
kind, a *white* body, which space flows out of. Run backwards in time, a black body's flow is a white body's, and
general relativity's description of the space outside a body at rest does not say which way time runs. That gives a
sharp test. Take three pairs of bodies at rest, two black, two white, and a white one beside a black one. General
relativity's paths and times are the same for all three, so the model's should be too.

![Three panels, each a dashed vertical seam with flow arrows on both sides. Two black bodies: the arrows point away from the seam on both sides. Two white bodies: the arrows point into the seam on both sides. A white body and a black body: the arrows on both sides point the same way across the seam, from the white body's side to the black body's, but the arrows on the left slope up and those on the right slope down](../part2/images/seamkinds.svg)

*The flow at a seam, a little way off the line between the bodies. Between two black bodies space leaves the seam.
Between two white bodies it runs into the seam. Between a white body and a black body it goes through.*

- **Two black bodies.** The flow runs away from the seam on both sides. Its jump is straight across the seam, and
  the two regions' clocks agree on the seam.
- **Two white bodies.** This is two black bodies run backwards. The flow runs into the seam on both sides, and the
  clocks agree.
- **A white body and a black body.** The flow goes through the seam. Its part across the seam is the same on both
  sides, and its part along the seam turns round. So no space is made at the seam and none is lost, but the flow
  slides past itself there.

The reason is short. The white body's flow runs up its $S$, and the black body's runs down its own. On the seam the
two bodies' $S$ rise at the same rate, so the flow's jump is the sum of the two slopes, where before it was their
difference. The sum of two slopes of equal size is at right angles to their difference, so the jump that used to
point across the seam now points along it.

The clocks change in the same way. Here $t$ is the *static time*, the time that general relativity uses for bodies at
rest, which is the same everywhere and knows nothing of the flow. A black body's region keeps the time
$T = t + S/c^2$, and a white body's keeps $T = t - S/c^2$. On the seam they differ by $(S_0 + S_1)/c^2$, the sum of
the two, which is not constant along the seam. For two solar masses 200,000 km apart:

| Where on the seam, from the line between the bodies | The flow's speed | The flow's jump, along the seam | The two regions' clocks differ by |
| --- | --- | --- | --- |
| on the line | 0.0077 c | 0 | 8.05 ms |
| 30,000 km | 0.0075 c | 0.0038 c | 8.25 ms |
| 100,000 km | 0.0065 c | 0.0083 c | 9.78 ms |
| 300,000 km | 0.0043 c | 0.0078 c | 15.4 ms |
| 1,000,000 km | 0.0024 c | 0.0047 c | 29.2 ms |

*(These come from the exact flow, so they do not depend on a step.)*

No seam can make these clocks agree. The sum $S_0 + S_1$ is smallest all along the line between the bodies, where it
has one value, so any curve on which the clocks agree goes round both bodies, and cannot separate them. The flow also
has a swirl round the seam. Going round a loop that crosses the seam at 30,000 km and at 300,000 km from the line,
and adding up the flow along the way, gives 6.42 × 10¹⁴ m²/s. That is 7.14 ms once divided by $c^2$, the same as the
change in the clocks' disagreement between those two places. For two bodies of the same kind it is zero.

<iframe src="../../viewer/index.html?player&run=../runs/whiteBlackPair/white_and_black.full.json" width="100%" height="560" loading="lazy" title="Particles past a white body and a black body"></iframe>

*A white body (left, open circle) and a black body (right), with the flow running out of one, through the seam
(dashed) and into the other. Three particles cross: the model, space curved (solid), and general relativity
(dashed).*
[Open full screen](../../viewer/index.html?run=../runs/whiteBlackPair/white_and_black.full.json){ target=_blank } ·
[two white bodies](../../viewer/index.html?run=../runs/whiteBlackPair/two_white.full.json){ target=_blank } ·
[two black bodies](../../viewer/index.html?run=../runs/whiteBlackPair/two_black.full.json){ target=_blank }

### Light

Light is sent across each pair's seam, with space curved, and compared with general relativity from the same start.
The paths are about a million kilometres long.

| Light | Two black: furthest from general relativity's path | Two white | White and black | White and black: its time against general relativity's |
| --- | --- | --- | --- | --- |
| across the middle, 30,000 km off the line | 23 m | 12 m | 98 m | −8.25 ms |
| across, 300,000 km off the line | 4 m | 4 m | 15 m | −15.39 ms |
| at 45° to the seam | 76 m | 68 m | 21 m | −8.57 ms |
| passing 20,000 km from each body | 38 m | 15 m | 68 m | −8.14 ms |
| across the middle the other way, from the black body's side | 23 m | 12 m | 121 m | +8.25 ms |

*(Halving the step changes the paths by a few metres and the times by about a billionth of a second. The last path
of the mixed pair changes from 137 m to 121 m. The steps are 2 and 1 milliseconds, by the midpoint rule. For two of a
kind the times agree with general relativity's to within 4 × 10⁻⁸ s.)*

The paths are right for all three pairs. Light crossing the mixed pair's seam stays within about a hundred metres of
general relativity's path, the same as for two of a kind. But its times are off by exactly the clocks' disagreement.
The light crossing 30,000 km off the line arrives 8.25 ms out, which is what the two regions' clocks differ by there,
because the model's rule carries the flow's time across the seam. If the crosser carries the static time $t$ across
instead, and the flow's time is allowed to jump by the disagreement, the same paths have times within
1.3 × 10⁻⁷ s of general relativity's. For two of a kind this is the same rule as before, because there the flow's
time does not jump.

### Particles

Particles are sent across each pair's seam in the same way.

| Particle | Two black: furthest from general relativity's path | Two white | White and black | White and black: its time against general relativity's | The same, with the static time carried across |
| --- | --- | --- | --- | --- | --- |
| 3,000 km/s across the middle | 21 km | 12 km | 2.2 km | −8.19 ms | −0.13 ms |
| the same, the other way | 21 km | 12 km | 11 km | +8.78 ms | +0.72 ms |
| 1,000 km/s, 100,000 km off the line | 0.28 km | 0.56 km | 0.77 km | −9.46 ms | +0.20 ms |

*(Halving the step changes these by tens of metres and a few millionths of a second. The steps are 0.02 and 0.01 s,
by the midpoint rule.)*

The pattern is the same as for light. The kilometres left are the correction that Part 2's model leaves out for a
mass moving between two bodies, as on [Crossing a Seam](../seams/crossing.md#paths-crossing). The particle's own
clock agrees with general relativity's to a fraction of a millisecond in every case. Only the flow's time is off, by
the clocks' disagreement, and carrying the static time across removes that.

An orbit round both bodies crosses the seam 27 times. It ends the same distance from general relativity's orbit for
all three pairs, but that distance still changes by a large fraction when the step is halved, so no figure is given
for it here.

### Which momentum is kept

[Crossing a Seam](../seams/crossing.md#the-rule) explains the rule for two bodies of the same kind as keeping the
energy and the momentum along the seam. That wording is right there only because the flow's jump is across the seam.
For the mixed pair the jump is along the seam, and the two wordings part company:

| Rule, for a white body and a black body | Light: its turn at the seam | Light: furthest from general relativity's path |
| --- | --- | --- |
| Keep the momentum at right angles to the flow's jump | 2 to 5 × 10⁻⁸ rad | 15–121 m |
| Keep the momentum along the seam | 3.8 to 8.1 × 10⁻³ rad | 1,600–4,600 km |

The second rule kinks light by the flow's jump as a fraction of the speed of light, and a slow particle by as much
as a radian. The rule that works uses the direction of the flow's jump, wherever that points, as
[the rule in general](../seams/crossing.md#the-rule-in-general) does.

## Carrying one time across

In the third way the regions keep their own times, and the time still jumps at the seam. But what crosses carries
across a time that every region shares, not the time of the region it leaves. For bodies at rest that can be the
static time, as for the white and black pair above. Moving bodies have one too. General relativity's description of
moving bodies, to the first order beyond Newton, has a time of its own, which is the same everywhere and knows
nothing of the flow, and which is the static time when the bodies are at rest. Physicists call it harmonic time.
Something crossing keeps its place, its moment in that time, and its energy and momentum as general relativity
describes them. Only the way they are written changes, from one region's time to the other's, as
[Crossing a Seam](../seams/crossing.md#the-rule-in-general) sets out.

**Light past Jupiter.** Light past the moving Jupiter was run again with this rule. Here the carried flow is
corrected. In each region it is general relativity's own description of the moving bodies, to the first order beyond
Newton, with its time changed to the time kept by clocks falling with that region's space. Anything left then comes
from the crossing, from the step, or from a small error in how the flow carries the other body's tide:

| Light past a moving Jupiter, the carried flow corrected: how far from general relativity (µas) | Passing at 1 Jupiter radius | At 10 Jupiter radii |
| --- | --- | --- |
| Each region's own time carried across | 200,202 | 182,219 |
| General relativity's time carried across | 0.66 | 0.55 |
| General relativity's time carried across, with Jupiter on an ellipse | 0.66 | 0.55 |

*(The test is the same as above, with rays 0.6 AU either side of Jupiter. They cross the seam about 0.5 AU from Jupiter,
on the way in and on the way out. The rays are stepped by the midpoint rule, each step a thousandth of the distance
to the nearest body for the first row and half that for the other two. Halving the step changes the first row by
less than a microarcsecond, and the other two by at most 0.14 µas.)*

With each region's own time carried across, the corrected flow is off by the same fifth of a second of arc as the
flat one, so the corrections do nothing for the seam. With general relativity's time carried across, it comes within
a microarcsecond of general relativity, as one potential does. It does as well with Jupiter on an ellipse of
eccentricity 0.5, passing its closest point to the Sun and moving 1.22 times as fast as on its circle. The
corrections are still needed. Without them, and with Jupiter on the ellipse, the carried flow with space curved is
36 µas off at 1 Jupiter radius even with general relativity's time carried across, which is more than the 10 µas the
radio telescopes measured to.

**A white body and a black body in motion.** The two bodies go round each other, a solar mass each, 200,000 km apart,
each moving at 576 km/s. Each carries its flow with it, as in [Part 3](../part3/dynamic-models.md), and the flow in
each region is corrected in the same way, so this run tests the crossing, not the flow. The same run is made with
two black bodies, and the light is followed for 1.1 million km:

| Light, the bodies moving: how far it ends from general relativity's | White and black, each region's own time carried across | White and black, general relativity's time carried across | Two black, each region's own time carried across | Two black, general relativity's time carried across |
| --- | --- | --- | --- | --- |
| across the middle, 30,000 km off the line | 560 km | 6.4 km | 2,313 km | 4.6 km |
| across, 300,000 km off the line | 937 km | 32.5 km | 2,341 km | 23.9 km |
| at 45° to the seam | 362 km | 4.4 km | 3,243 km | 3.3 km |
| across the middle the other way, from the black body's side | 573 km | 6.4 km | 2,310 km | 4.0 km |

*(How far the light ends to one side of general relativity's light, after 1.1 million km. The steps are 0.002 and
0.001 of the distance to the nearest body, by the midpoint rule, and the two agree to within 3 metres.)*

Carrying each region's own time across fails. The mixed pair's light ends up to 1.5 × 10⁻³ radians from general
relativity's direction, and its time is off by the jump in the clocks at the seam, 7.1 to 7.6 ms. Two black bodies
fail as well. Once the bodies move, their clocks disagree on this seam too, because each region's time has a part
from its own body's motion, and the two bodies move in opposite directions.

Carrying general relativity's time across works for both pairs. The mixed pair's light ends within 33 km of general
relativity's, and two black bodies' light within 24 km. What is left is of the same size for both, so it is not the
white body's doing. It is the flow's own error near the seam, where the other body's tide is as strong as the body's
own pull. The light's time is 28 to 56 microseconds early for the mixed pair, and 26 to 51 for two black bodies. About
34 microseconds of that is a slow drift of every region's clocks against general relativity's time over the light's
3.7 seconds of travel. The drift is the same on both sides of the seam, so the crossing plays no part in it.

The single body moving at 0.1 c, at the top of this page, has not been run with general relativity's time carried
across.

## What this shows

- **The clocks need not agree on a seam.** What must be carried across is a time that both regions share. At rest
  that is the static time, and with the bodies moving it is general relativity's time for moving bodies. Carrying
  each region's own time across works only where the times agree, and fails once bodies move.
- **A seam need not make space.** The mixed pair's seam has space flowing straight through it. This is more evidence
  that the space a seam appears to make is bookkeeping ([What a Seam Means](../seams/meaning.md#space-made-at-the-seam)).
- **The model passes the white and black test.** With the static time carried across, the three pairs at rest give
  the same paths and times to the accuracy that Part 2's model has anywhere. With general relativity's time carried
  across, light crossing the seam of the pair going round each other is as near general relativity's as for two
  black bodies.

There is no exact solution of general relativity for a white hole beside a black hole to compare with. The
comparison is with general relativity to the first order beyond Newton, where the outside of each body is the same
for both kinds.

*The code: studies/seam_moving.py (the body moving at 0.1 c) and studies/seam_players.py (its player);
engine/carried.py and studies/light_two_rays.py (the carried flow past Jupiter); studies/white_black_pair.py (the
three pairs at rest, the seam's checks and the player), one of whose rules carries the static time across, where the
engine's usual rule carries the flow's time; studies/eccentric_light.py (the carried flow corrected, the first row of
its table run as eccentric_light.py 0.6 0.002, the ray length in AU and the step, and the other two as
eccentric_light.py 0.6 0.001 with EL_CASES set to 'corrected, one clock'); studies/white_black_moving.py (the pairs in
motion). The flow in motion is engine/carried.py's FreeFallPN, and the crossing that carries general relativity's
time is engine/metric.py's crossClock.*
