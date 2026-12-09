# Conclusion

!!! abstract "Key points"
    - For bodies at rest, a flow with no swirl and space stretched across it is general relativity to the first order beyond Newton.
    - It passes every test with light and clocks. A mass moving among several bodies needs one further correction to the flow, which the last model adds.
    - Every body so far was held still, and real bodies move.

## Where we started

Part 1 ended with a single body, where flowing space is general relativity exactly. A second body raised a problem
that one body never did: the bodies' potentials say how fast space must flow, but nothing says which way. At the point
between two equal bodies, where their pulls cancel, space must still move fast, and in no particular direction.

## What we built

The [hollow sphere](hollow-sphere.md), with no pull inside but a deep potential, showed the problem at its simplest.
It also gave a rule for places where space flows two ways at once: something crossing one changes reference frame,
keeping its velocity relative to it, so that its energy is the same on both sides.

The [potential flow](potential-flow.md) chose the direction the way one body already does: space flows with no
swirl, down the paths of things falling from rest far away. That gives each body a region of its own, and seams where
the regions meet, crossed by the hollow sphere's rule. It gives Newton's gravity and general relativity's clocks
exactly. It failed the first test beyond them, lunar laser ranging.

[Curved space](curved-space.md) fixed that with the same clocks, a flow that is only very slightly slower, and space
stretched across the flow by $u^2/c^2$. That is not a guess. [Deriving Curved Space](deriving-curved-space.md) shows
it is what general relativity gives for bodies at rest, with time kept by clocks falling from far away. For one body
it is flat space in other coordinates, so Part 1 stands; with more, it carries the bodies' effects on each other.
[The Flow Corrected](corrected-flow.md) adds the one correction to the flow that a moving mass needs, and
[Multiple Bodies](multiple-bodies.md) takes the model to three bodies.

## The scorecard

The table gives each model's result on each test. The first two are the obvious ways of combining two flows, from
[The Two Body Problem](two-body-problem.md). They were not kept, so they have letters in place of numbers, and
[The Discarded Models](../rabbit-holes/discarded-models.md) has a page on each.

| Test | 2.A Added flows | 2.B Flow along g | 2.1 Potential flow | 2.2 Curved space | 2.3 The flow corrected |
| --- | --- | --- | --- | --- | --- |
| Space falls at Newton's g (at the Earth's surface, the Sun 1 AU away) | ❌ out by 74 m/s² | ❌ out by 0.54 m/s² | ✅ within 1 × 10⁻⁸ m/s² | ✅ within 2 × 10⁻⁷ m/s² | ✅ within 8 × 10⁻⁷ m/s², not settled |
| Clocks on the Earth and in GPS orbit | ❌ out by up to 69 µs in a day | not run  | ✅ rates within 2 parts in 10¹⁶ | ✅ rates within 7 parts in 10¹⁸ | ✅ rates within 1 part in 10¹⁸ |
| Orbits round two bodies, crossing the seam (Newton's orbits) | not run  | not run  | ✅ within 0.0004° an orbit | ✅ within 0.0004° an orbit | ✅ within 0.0004° an orbit |
| Orbits round three bodies, crossing three seams an orbit (Newton's orbits) | not run  | not run  | ✅ within 0.0002° an orbit | ✅ within 0.0002° an orbit | built for two bodies only |
| Lunar laser ranging (measured: 2.8 ± 4.1 mm) | ❌ 1.07 m | ❌ 0.60 m | ❌ 0.12 m | ✅ 0.0 mm | ✅ 0.0 mm |
| Light past Jupiter (measured: under 10 µas) | ❌ 6,400 µas | ❌ 760 µas | ❌ 410 µas | ✅ 0.35 µas | ✅ 0.35 µas |
| Through a hollow sphere (the faller's clock) | not run  | not run  | ❌ 5.4% long, which is first order | ✅ 0.47% long, which is second order | ✅ 0.45% long |
| A mass at 3,000 km/s passing two bodies of the Sun's mass (general relativity's path) | not run  | not run  | not run  | ❌ 9.0 km off (light: 34 m) | ✅ 94 m off |

*(The lunar ranging figure is the term that follows the Moon's angle from the Sun, less general relativity's. The
figure for light past Jupiter is the bending with the Sun and Jupiter together less each alone, for light passing
1 Jupiter radius out, which general relativity makes 0.33 microarcseconds (µas). In the last row the two bodies are
at rest and 200,000 km apart, and the mass moves past them for about 900,000 km without crossing the seam, as on
[Crossing a Seam](../seams/crossing.md#paths-crossing). Light on a path beside it, along the seam and 1,000 km from it,
stays within 34 m of general relativity's with model 2.2. [The Flow Corrected](corrected-flow.md#the-test) sends light on a different path, where model 2.2 stays within 21 m and model 2.3 within 2.4 m. The mass's figures are at a step of 0.05 seconds, and model 2.3's 94 m is the step's own error ([The Flow Corrected](corrected-flow.md#the-test)). The flow along g keeps clocks held still right, since its speed is the potential's.
For a moving clock the flow's direction matters too, and that was not run. For models 2.1, 2.2 and 2.3, the rows on falling, the clocks, the orbits and the hollow sphere are from studies/part2_scorecard.py. The orbits' 0.0004° round two bodies is the simulation's step. Round three bodies, models 2.1 and 2.2 agree with each other to 0.00001° an orbit, and the 0.0002° is as closely as that test can tell ([Multiple Bodies](multiple-bodies.md#curved-space-with-three)). Model 2.3's figure for falling changes as its correction's grids are made finer, and has not settled ([The Flow Corrected](corrected-flow.md#one-figure-that-has-not-settled)).)*

Model 2.2 is the first to pass every test with light and with clocks, and it passes as general relativity does: for bodies at rest, to the first
order beyond Newton, it is general relativity, written as flowing space. It fails the last row, because a mass moving among several bodies needs one
further small correction to the flow. Model 2.3 adds that correction and passes the last row, with lunar ranging and light past Jupiter unchanged. On the other rows it does as model 2.2 does.

## What is left

Two things are left.

The first is an open question about the flow itself. Where space meets itself, at the hollow sphere's walls or at
the seams between bodies, the rule says how things cross, but not what the space does: it flows into a seam, or out of
one, from both sides at once. [Seams](../seams/index.md), the section after this Part, finds that this is bookkeeping. A seam is a fold in the flow's time,
where it hands over from one body's observers to the other's, and how much space it seems to make depends on where it
is put, while moving it changes paths by only tens of metres in a million kilometres.

The second is the bodies. Every test in Part 2 held them still. Real bodies move: the Moon round the Earth, the Earth
round the Sun, two stars round each other. Moving bodies carry their flows with them, and that is where the next tests
are.

!!! example "Going further"
    - [The Discarded Models](../rabbit-holes/discarded-models.md): models 2.A and 2.B in full.
    - [Two Checks on Every Model](../rabbit-holes/two-checks.md): two quick checks applied to every model in Part 2.
