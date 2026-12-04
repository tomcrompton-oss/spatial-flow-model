# 2.B Flow Along g

!!! wrong-turn "Wrong turn"
    The flow's speed is taken from the potential and pointed along Newton's pull. The speed is right, and the model that was kept keeps it. The direction is wrong: space falls at the wrong rate, by 0.54 m/s² at the Earth.

*A model that was not kept. It is introduced in [The Two Body Problem](../part2/two-body-problem.md).*

## The idea

[Added flows](added-flows.md) got the flow's speed wrong. So fix the speed first. The potentials of two bodies add,
and the flow's speed is set by the potential:

$$
u = \sqrt{\frac{2GM_1}{r_1} + \frac{2GM_2}{r_2}}
$$

That leaves the direction. Space falls towards where the pull is, so point the flow along Newton's $g$, the
direction a ball let go at rest would start to fall.

## Why it was worth trying

Round one body this is exactly Part 1's flow: the speed is the escape speed, and $g$ points straight in. It keeps
every clock that is held still at general relativity's rate, because the speed is right everywhere. And $g$ is the
one direction that Newton's gravity already supplies at every place.

## Why it fails

It fails in two ways.

- **It has no direction where $g$ is zero.** Midway between two equal bodies the pulls cancel. The potential there is
  deep, so space must be moving fast, but $g$ gives it no direction to move in. Just above and below that point the
  flow comes in, and just to either side it leaves towards the bodies.

![Two equal bodies at rest. Grey lines join points of equal potential. Blue arrows show space falling at the speed the potential sets, along g. At the centre itself there is a question mark](../part2/images/twobodies.svg)

*Space falling at the speed the potential sets, along g, round two equal bodies. At the point midway between them it has a speed but no direction.*

- **It swirls, so space falls at the wrong rate.** A flow speeds up at Newton's $g$ only if it has the right speed
  *and* no swirl. The lines of $g$ round two bodies are not the lines a swirl-free flow of that speed would follow.
  So the flow along $g$ has some swirl between the bodies, and space moving with it does not quite fall at $g$. The
  swirl itself was not measured. The error in how fast space falls was, and it is in the table below.

## The tests

With the Sun held 1 AU from the Earth:

| Test | Flow along g | Measured, or general relativity |
| --- | --- | --- |
| How fast space falls at the Earth's surface | out by 0.54 m/s² | Newton's 9.8 m/s² |
| Clocks held still | right, since the speed is the potential's | agrees with general relativity |
| Lunar laser ranging, the term that follows the Moon's angle from the Sun | 0.60 m | (2.8 ± 4.1) mm |
| Light past Jupiter at 1 Jupiter radius | 760 µas off | under 10 µas |

*In this table, µas stands for microarcseconds. A microarcsecond is a millionth of an arcsecond.*

It is much closer than added flows, by a factor of a hundred in how fast space falls. But half a metre a second
squared at the Earth's surface is still far from Newton's gravity. A moving clock was not run in this model. Its
rate depends on the flow's direction as well as its speed.

On a wider check, [Two Checks on Every Model](two-checks.md) measures how far the flow is from falling at $g$ round
two equal bodies. For this flow the typical error is 17% of the bodies' combined pull.

## What replaced it

[Potential Flow](../part2/potential-flow.md), model 2.1. It keeps this model's speed and changes only the direction:
the flow follows the one set of lines that has no swirl. Space then falls at exactly $g$. The price is a seam between
the two bodies' regions, where the flow's direction jumps. That seam is the honest form of the question mark in the
diagram above.

[Flows With Curl](flows-with-curl.md) looks at what happens when a flow is allowed to swirl on purpose.

*The code: studies/lapse_two_bodies.py (lunar ranging and light past Jupiter), studies/flow_gravity.py (the flow
against g); the flow: `SpecialFlowCalculator(bodies, 2, direction='g')`.*
