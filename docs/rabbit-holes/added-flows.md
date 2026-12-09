# 2.A Added Flows

!!! dead-end "Dead end"
    Each body's own flow is added to the others' as arrows. Space then falls at the wrong rate, and clocks on the Earth are out by up to 69 microseconds in a day. There is no way on from here.

*A model that was not kept. It is introduced in [The Two Body Problem](../part2/two-body-problem.md).*

## The idea

Part 1 gave one body a flow: space falls straight in at the escape speed. With two bodies, the simplest thing to do
is to give each body its own flow and add the two together, as two winds or two currents add. At each place the flow
is

$$
\mathbf u = \mathbf u_1 + \mathbf u_2
$$

with $\mathbf u_1$ the flow that body 1 would have alone, and $\mathbf u_2$ the same for body 2.

## Why it was worth trying

It is the first thing anyone would try. Newton's gravity works this way: the pull of two bodies is the pull of one
added to the pull of the other. The flow round each body is already known exactly from Part 1, so nothing new has to
be worked out. And close to either body, or far from both, the added flow looks right.

## Why it fails

The trouble is that the model ties two things to the flow's *speed*, and speeds do not add the way pulls do.

- **Clocks.** A clock held still is slowed by its speed through space, so the flow's speed squared has to equal twice
  the potential, $u^2 = 2\Phi$. The potentials of two bodies add. But the square of two added flows is
  $u_1^2 + u_2^2 + 2\,\mathbf u_1\cdot\mathbf u_2$, and the last term should not be there.
- **Falling.** Space moving with the flow should speed up at Newton's $g$. That too holds only when the speed matches
  the potential.

The clearest case is the point midway between two equal bodies. The two flows there are equal and opposite, so they
cancel and space does not move. A clock held there would run at the rate of a clock far away. General relativity
says it runs slow by both bodies' time dilation together.

## The tests

With the Sun held 1 AU from the Earth:

| Test | Added flows | Measured, or general relativity |
| --- | --- | --- |
| How fast space falls at the Earth's surface | out by 74 m/s² | Newton's 9.8 m/s² |
| A clock on the equator | its rate is out by up to 5.2 parts in 10⁹, and the time it keeps by up to 69 µs in a day | agrees with general relativity |
| A clock in GPS orbit | its rate is out by up to 2.6 parts in 10⁹, and the time it keeps by up to 20 µs in a day | agrees with general relativity |
| Lunar laser ranging, the term that follows the Moon's angle from the Sun | 1.07 m | (2.8 ± 4.1) mm |
| Light past Jupiter at 1 Jupiter radius | 6,400 µas off | under 10 µas |

*In this table, µas stands for microarcseconds. A microarcsecond is a millionth of an arcsecond.*

The first row is the plainest. The Sun is 150 million kilometres away, and its flow past the Earth is 42 km/s. Added
to the Earth's own flow, it changes how fast space speeds up at the Earth's surface by several times $g$ itself.

<iframe src="../../viewer/index.html?player&run=../runs/multiBodyClocks/multiBody_clocks.full.json" width="100%" height="440" loading="lazy" title="Clocks on the Earth and in GPS orbit, with the flows added"></iframe>

*Each clock's rate less general relativity's, over a day, in parts in 10⁹. The flows added as vectors: on the equator
(blue) and in GPS orbit (green). The potential flow, model 2.1: on the equator (orange) and in GPS orbit (yellow),
both flat at zero.*
[Open full screen](../../viewer/index.html?run=../runs/multiBodyClocks/multiBody_clocks.full.json){ target=_blank }

On a wider check, [Two Checks on Every Model](two-checks.md) measures how far the flow is from falling at $g$ round
two equal bodies. For added flows the typical error is 70% of the bodies' combined pull.

## What replaced it

[Potential Flow](../part2/potential-flow.md), model 2.1. It adds the two bodies' *potentials*, which do add, takes
the flow's speed from the sum, and chooses the flow's direction so that the flow has no swirl. That keeps clocks
right and makes space fall at exactly Newton's $g$.

*The code: studies/multi_body_clocks.py (the clocks), studies/lapse_two_bodies.py (lunar ranging and light past
Jupiter), studies/flow_gravity.py (the flow against g); the flow: `SpecialFlowCalculator(bodies, 2,
combine='vectors')`.*
