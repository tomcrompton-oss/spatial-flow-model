# 3.C Turning Flow, Curved

!!! wrong-turn "Wrong turn"
    The turning flow with space stretched across it. That mends the bending of light, but the Moon's orbit then turns half as fast as it should.

*A model that was not kept. It is introduced in [Carrying the Flow](../part3/carrying-the-flow.md).*

## The idea

[The turning flow](turning-flow.md), model 3.B, bends light past the Sun 9.6 milliarcseconds (mas) too little. Part 2 met
the same kind of trouble with bodies at rest, and fixed it with [curved space](../part2/curved-space.md), model 2.2:
space is stretched across the flow by $u^2/c^2$. This model applies the same stretch to the turning flow. The stretch
is measured from the flow relative to the body it belongs to, so that it is the same in every frame.

## Why it was worth trying

Curving space is already part of the model by the end of Part 2, so a Part 3 flow without it would be a step
backwards. And it had just fixed lunar laser ranging and light past Jupiter for bodies at rest.

## What it gets right

| Light passing the Sun at | The turning flow, flat (3.B) | The turning flow, space curved (3.C) | Cassini allows |
| --- | --- | --- | --- |
| 2 solar radii | 9.59 mas short | 0.0012 mas over | 0.01 mas |
| 10 solar radii | 9.59 mas short | 0.0019 mas over | |
| 50 solar radii | 9.25 mas short | 0.014 mas over | |

Light, in curved space, sees only the flow's speed, not which way it points. The constant in $u^2$ then changes the
speed of light round the Sun evenly, and an even change bends nothing. What is left at 2 solar radii is a tenth of
Cassini's limit.

## Why it fails

Curving space hid the constant from light past the Sun. It did not remove it. Anything that is not light, and any
light that passes a body which is itself moving, still sees it.

| Test | The turning flow, flat (3.B) | The turning flow, space curved (3.C) | Measured |
| --- | --- | --- | --- |
| The Moon's de Sitter turn, $k$ (0 is general relativity's) | +0.47 | +0.48 | under 0.01 |
| What the Moon's fit leaves over 90 days | 0.28 m | 0.28 m | millimetres |
| Light past a moving Jupiter, at 1 Jupiter radius | not run | 9.1 µas off | to about 10 µas |
| Light past a moving Jupiter, at 10 Jupiter radii | 23.2 µas off | 23.4 µas off | to about 10 µas |

*In this table, µas stands for microarcseconds. A microarcsecond is a millionth of an arcsecond.*

The Moon's orbit turns about half as much as it should as the Earth carries it round the Sun, and curving space does
not change that at all. Lunar laser ranging measures that turn to better than 1%, so it would see the error at once.
[One Potential](../part3/one-potential.md) describes both tests.

The reason is the same constant as before. It reshapes the whole flow: the Sun's flow stops two thirds of the way to
the Earth, and the Earth's region reaches out to meet it. The Moon moves through that reshaped flow for months.

## What replaced it

[One Potential](../part3/one-potential.md), model 3.2. It sets the constant to zero, as in Parts 1 and 2, which gives
one potential for the whole plane with no frame to choose. It then needs no circles, and it works for any number of
bodies.

[Flows With Curl](flows-with-curl.md) follows the other way out of the same problem: keep a constant for each body
and let the flow swirl where their regions meet.

*The code: studies/lapse_moving.py (light past the Sun), studies/lapse_moon.py (the Moon, model 'turning, N = 1,
space from u from its body'), studies/light_two_rays.py (light past Jupiter); the model:
`MetricCalculator(FlowSpacetime(flow, transverse='source'))`.*
