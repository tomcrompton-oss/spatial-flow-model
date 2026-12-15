# A White Body Beside a Black Body

!!! abstract "Key points"
    - General relativity's outside of a body at rest is the same whether space flows into it or out of it. So a model that is right must give the same paths and times for two black bodies, two white bodies, and one of each.
    - Between a white body and a black one, space flows through the seam and slides along it. No space is made there.
    - The two regions' clocks disagree on that seam by milliseconds, and no choice of seam makes them agree.
    - With the crossing rule, paths still match general relativity's. Times match once the static time is carried across the seam.
    - With the bodies moving there is no static time, but general relativity's time for moving bodies can be carried across in the same way. Light crossing the seam of the pair going round each other is then as near general relativity's as for two black bodies.
    - The crossing rule worded as "keep the momentum along the seam" fails here. The rule that works keeps the momentum at right angles to the flow's jump.

So far both bodies have been *black*: space flows into them. [White Holes](../part1/white-holes.md) met the other
kind, a *white* body, which space flows out of. Run backwards in time, a black body's flow is a white body's, and
general relativity's description of the space outside a body at rest does not say which way time runs. That gives a
sharp test. Take three pairs of bodies at rest, two black, two white, and a white one beside a black one. General
relativity's paths and times are the same for all three, so the model's should be too.

## Three kinds of seam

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

The clocks change in the same way. Here $t$ is the *static time*, the time that general relativity uses for bodies
at rest, which is the same everywhere and knows nothing of the flow. A black body's region keeps the time
$T = t + S/c^2$, and a white body's keeps $T = t - S/c^2$. On the seam they now differ by $(S_0 + S_1)/c^2$, the sum of the two, and the sum is not constant
along the seam. For two solar masses 200,000 km apart:

| Where on the seam, from the line between the bodies | The flow's speed | The flow's jump, along the seam | The two regions' clocks differ by |
| --- | --- | --- | --- |
| on the line | 0.0077 c | 0 | 8.05 ms |
| 30,000 km | 0.0075 c | 0.0038 c | 8.25 ms |
| 100,000 km | 0.0065 c | 0.0083 c | 9.78 ms |
| 300,000 km | 0.0043 c | 0.0078 c | 15.4 ms |
| 1,000,000 km | 0.0024 c | 0.0047 c | 29.2 ms |

*(These come from the exact flow, so they do not depend on a step.)*

**No seam can make the clocks agree.** The sum $S_0 + S_1$ is smallest all along the line between the bodies, where
it has one value. So any curve on which the clocks agree goes round both bodies, and cannot separate them. This is
the first of [the conditions for a seam](conditions.md) failing, and it fails for every choice of seam.

**The flow has a swirl round the seam.** Go round a loop that crosses the seam at two heights, adding up the flow
along the way. For two bodies of the same kind the total is zero. For the mixed pair it is the change in
$S_0 + S_1$ between the two heights. For a loop crossing at 30,000 km and 300,000 km it is 6.42 × 10¹⁴ m²/s, which
is 7.14 ms once divided by $c^2$, the same as the change in the clocks' disagreement.

<iframe src="../../viewer/index.html?player&run=../runs/whiteBlackPair/white_and_black.full.json" width="100%" height="560" loading="lazy" title="Particles past a white body and a black body"></iframe>

*A white body (left, open circle) and a black body (right), with the flow running out of one, through the seam
(dashed) and into the other. Three particles cross: the model, space curved (solid), and general relativity
(dashed).*
[Open full screen](../../viewer/index.html?run=../runs/whiteBlackPair/white_and_black.full.json){ target=_blank } ·
[two white bodies](../../viewer/index.html?run=../runs/whiteBlackPair/two_white.full.json){ target=_blank } ·
[two black bodies](../../viewer/index.html?run=../runs/whiteBlackPair/two_black.full.json){ target=_blank }

## Light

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

**The paths are right for all three pairs.** Light crossing the mixed pair's seam stays within about a hundred
metres of general relativity's path, the same as for two of a kind.

**The times are off by exactly the clocks' disagreement.** The light crossing 30,000 km off the line arrives 8.25 ms
out, and 8.25 ms is what the two regions' clocks differ by there. The model's rule carries the flow's time across
the seam, and for the mixed pair the flow's time is not the same on the two sides.

**Carrying the static time across puts the times right.** If the crosser carries the static time $t$ across, and the
flow's time is allowed to jump by the disagreement, the same paths have times within 1.3 × 10⁻⁷ s of general
relativity's. For two of a kind this is the same rule as before, because there the flow's time does not jump.

## The rule that works, and the one that does not

[Crossing a Seam](crossing.md#the-rule) explained the rule for two bodies of the same kind as keeping the energy
and the momentum along the seam. That wording is right there only because the flow's jump is across the seam. For
the mixed pair the jump is along the seam, and the two wordings part company:

| Rule, for a white body and a black body | Light: its turn at the seam | Light: furthest from general relativity's path |
| --- | --- | --- |
| Keep the momentum at right angles to the flow's jump | 2 to 5 × 10⁻⁸ rad | 15–121 m |
| Keep the momentum along the seam | 3.8 to 8.1 × 10⁻³ rad | 1,600–4,600 km |

The second rule kinks light by the flow's jump as a fraction of the speed of light, and a slow particle by as much
as a radian. So the rule is the one [What Makes a Seam](conditions.md) gives as its second condition: it uses the
direction of the flow's jump, wherever that points.

Two faults in the simulation's rule turned up here, and both are mended.

- **A particle between two white bodies bounced.** Keeping the energy leaves two possible momenta across the seam.
  Where the flow runs into the seam from both sides, a particle crossing slower than the flow was given the wrong
  one and sent back, over and over. The rule now starts from the momentum that keeps the particle's velocity.
- **Light crossing from the black body's side was turned.** For the mixed pair the two possible momenta are close
  together, and the rule found neither. Light was turned by 4 × 10⁻⁴ radians and ended 236 km from general
  relativity's path. The rule now starts from the momentum that keeps the light's direction, and the path is 121 m
  out, as in the table above.

## Particles

Particles are sent across each pair's seam in the same way.

| Particle | Two black: furthest from general relativity's path | Two white | White and black | White and black: its time against general relativity's | The same, with the static time carried across |
| --- | --- | --- | --- | --- | --- |
| 3,000 km/s across the middle | 21 km | 12 km | 2.2 km | −8.19 ms | −0.13 ms |
| the same, the other way | 21 km | 12 km | 11 km | +8.78 ms | +0.72 ms |
| 1,000 km/s, 100,000 km off the line | 0.28 km | 0.56 km | 0.77 km | −9.46 ms | +0.20 ms |

*(Halving the step changes these by tens of metres and a few millionths of a second. The steps are 0.02 and 0.01 s,
by the midpoint rule.)*

The pattern is the same as for light. The mixed pair's paths are as good as those of two of a kind. The kilometres
left are the correction that Part 2's model leaves out for a mass moving between two bodies, as on
[Crossing a Seam](crossing.md#paths-crossing). The particle's own clock agrees with general relativity's to a
fraction of a millisecond in every case. Only the flow's time is off, by the clocks' disagreement, and carrying the
static time across removes that.

An orbit round both bodies crosses the seam 27 times. With the mended rule it ends the same distance from general
relativity's orbit for all three pairs. That distance still changes by a large fraction when the step is halved, so
no figure is given for it here.

## In motion

This part uses moving bodies, which the main text reaches in [Part 3](../part3/dynamic-models.md), and it can be left
until Part 3 has been read.

[One Time or Many](../rabbit-holes/one-time-or-many.md) argued that once the bodies move, a seam whose clocks
disagree should fail, because there is no static time to carry across. But moving bodies do have a time that every
region shares. General relativity's description of moving bodies, to the first order beyond Newton, has a time of its
own. Like the static time, it is the same everywhere and knows nothing of the flow. For bodies at rest it is the
static time. Physicists call it harmonic time.

So the rule that carries the static time across can be used with the bodies moving. Each region's clocks are set
ahead of general relativity's by an amount $\tau$. For a black body at rest $\tau$ is $S/c^2$, and for a white body it
is $-S/c^2$. Once the bodies move, each region's $\tau$ also has a part from its own body's motion. Something crossing
the seam keeps its place, its moment in general relativity's time, and its energy and momentum as general relativity
describes them. Only the way they are written changes, from one region's time to the other's. In the new region's
time, its moment moves by the jump in the clocks, $\Delta\tau$. Its momentum changes by its energy times the slope of
that jump, and its energy changes by its energy times the rate at which the jump changes with time:

$$
T_\text{after} = T_\text{before} + \Delta\tau, \qquad
\mathbf p_\text{after} = \mathbf p_\text{before} + E\,\nabla\Delta\tau, \qquad
E_\text{after} = E_\text{before}\Big(1 - \frac{\partial\,\Delta\tau}{\partial t}\Big)
$$

With the bodies at rest the jump doesn't change with time, so the energy is kept, and this is the rule that carries
the static time across.

??? derivation "The crossing, from a change of clocks"
    A region's own time is $T = t + \tau$ at each place, where $t$ is general relativity's time. A moving thing's
    energy and momentum are the parts of one object, which is written differently in each time. Let $E$ and
    $\mathbf p$ be its energy and momentum in the region's time, and $E_t$ and $\mathbf p_t$ in general relativity's.
    Changing from $T$ to $t$ at the same place and moment gives

    $$
    E_t = E\,\Big(1 + \frac{\partial \tau}{\partial t}\Big), \qquad \mathbf p_t = \mathbf p - E\,\nabla\tau
    $$

    Crossing the seam keeps the place, $t$, $E_t$ and $\mathbf p_t$. Writing them in the region before and in the
    region after, and keeping the first order beyond Newton, gives

    $$
    T_\text{after} - T_\text{before} = \Delta\tau, \qquad
    \mathbf p_\text{after} - \mathbf p_\text{before} = E\,\nabla\Delta\tau, \qquad
    E_\text{after} - E_\text{before} = -E\,\frac{\partial\,\Delta\tau}{\partial t}
    $$

    where $\Delta\tau = \tau_\text{after} - \tau_\text{before}$ is the jump in the clocks at the seam.

To test it, the two bodies go round each other, a solar mass each, 200,000 km apart, each moving at 576 km/s. Each
carries its flow with it, as in [Part 3](../part3/dynamic-models.md). In each region the flow is general relativity's
own description of the moving bodies, to the first order beyond Newton, with its time changed to the time kept by
clocks falling with that region's space. That description is general relativity's, apart from a small error in how
it carries the other body's tide. So this run tests the crossing, not the flow. The same run is made with two black
bodies, and the light is followed for 1.1 million km:

| Light, the bodies moving: how far it ends from general relativity's | White and black, each region's own time carried across | White and black, general relativity's time carried across | Two black, each region's own time carried across | Two black, general relativity's time carried across |
| --- | --- | --- | --- | --- |
| across the middle, 30,000 km off the line | 560 km | 6.4 km | 2,313 km | 4.6 km |
| across, 300,000 km off the line | 937 km | 32.5 km | 2,341 km | 23.9 km |
| at 45° to the seam | 362 km | 4.4 km | 3,243 km | 3.3 km |
| across the middle the other way, from the black body's side | 573 km | 6.4 km | 2,310 km | 4.0 km |

*(How far the light ends to one side of general relativity's light, after 1.1 million km. The steps are 0.002 and
0.001 of the distance to the nearest body, by the midpoint rule, and the two agree to within 3 metres.)*

Carrying each region's own time across fails, as One Time or Many expected. The mixed pair's light ends up to
1.5 × 10⁻³ radians from general relativity's direction, and its time is off by the jump in the clocks at the seam,
7.1 to 7.6 ms. Two black bodies fail as well. Once the bodies move, their clocks disagree on this seam too, because
each region's time has a part from its own body's motion, and the two bodies move in opposite directions.

Carrying general relativity's time across works for both pairs. The mixed pair's light ends within 33 km of general
relativity's, and two black bodies' light within 24 km. What is left is of the same size for both, so it is not the
white body's doing. It is the flow's own error near the seam, where the other body's tide is as strong as the body's
own pull. The light's time is 28 to 56 microseconds early for the mixed pair, and 26 to 51 for two black bodies. About
34 microseconds of that is a slow drift of every region's clocks against general relativity's time over the light's
3.7 seconds of travel. The drift is the same on both sides of the seam, so the crossing plays no part in it.

## What this shows

- **A seam need not make space.** The mixed pair's seam has space flowing straight through it. This is more
  evidence that the space a seam appears to make is bookkeeping ([What a Seam Means](meaning.md)).
- **The clocks need not agree on a seam.** What must be carried across is a time that both regions share. At rest
  that is the static time. With the bodies moving it is general relativity's time for moving bodies. Carrying each
  region's own time across fails once the bodies move, as it did for an earlier model
  ([One Time or Many](../rabbit-holes/one-time-or-many.md)).
- **The model passes the test.** With the rule as it now stands, and the static time carried across, the three
  pairs give the same paths and times to the accuracy Part 2's model has anywhere.
- **The crossing passes in motion too.** With general relativity's time carried across, light crossing the seam of
  the pair going round each other is as near general relativity's as for two black bodies.

There is no exact solution of general relativity for a white hole beside a black hole to compare with. The
comparison is with general relativity to the first order beyond Newton, where the outside of each body is the same
for both kinds.

*The code: studies/white_black_pair.py (the three pairs, the seam's checks and the player). The rule that carries
the static time across is one of that study's rules. The engine's usual rule carries the flow's time.
studies/white_black_moving.py (the pairs in motion). Its flow is engine/carried.py's FreeFallPN, and the crossing
that carries general relativity's time is engine/metric.py's crossClock, which the engine uses when a flow's regions
share one clock.*
