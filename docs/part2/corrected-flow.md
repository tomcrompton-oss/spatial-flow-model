# The Flow Corrected

!!! abstract "Key points"
    - Model 2.3 adds one small correction to the flow, so that clocks moving with space keep the time to the first order beyond Newton.
    - With it, a fast mass passing two bodies follows general relativity's path to within the run's own error, where model 2.2 was 9 km out.
    - Lunar laser ranging and light past Jupiter come out as they did with model 2.2, and so do the clocks, the orbits and the hollow sphere.
    - Close to the lighter of two very unequal bodies, the correction is not yet worked out finely enough to give the fall of a slow mass.
    - The correction has to be worked out along every flow line beforehand, which takes from a few minutes to about twenty for each pair of bodies.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Orders of Approximation](../explanatory-notes/orders.md): what "to the first order beyond Newton" means.
    - [Checking a Simulation](../explanatory-notes/checking-a-simulation.md): why a result is run again at half the step.

[Curved Space](curved-space.md) passes every test with light and with clocks. It fails one test with a fast mass,
which the [scorecard](conclusion.md#the-scorecard) lists last. This page finds what model 2.2 leaves out, puts it
in, and runs that test again, with the tests model 2.2 passed. The result is model 2.3.

!!! note "Reader's note"
    The result of this page is that the flow gains a correction of a few parts in 100,000, which changes its
    direction slightly as well as its speed. The mathematics behind it is in a box that stays shut unless you open
    it.

## What model 2.2 leaves out

[Deriving Curved Space](deriving-curved-space.md) asked that clocks moving with space keep the time, and found that
the flow must be very slightly slower than the escape speed: $u^2 = 2\Phi(1 - \Phi/c^2)$. That is a shortcut. It
changes the flow's speed and leaves its direction alone.

Round one body that is all that is needed. Round two bodies the full condition asks for a little more, in two ways.

- **The slowing depends on the other body.** Each body's potential is itself lessened by the other body's
  potential at it, and the flow's speed should allow for that.
- **The correction is not always along the flow.** Where the flow does not run along the pull, part of the
  correction is sideways, and a change of speed cannot supply it.

For light both are too small to matter, because light is affected by them only at the order beyond the one Part 2
works to. A mass is affected at Part 2's own order, and that is the failure on the scorecard.

## The correction

General relativity for bodies at rest has one more term than model 2.2 used. It is each body's potential
multiplied by the other bodies' potential at that body, and with one body it is zero. Asking again that clocks
moving with space keep the time, with that term in, gives the flow a small correction, $\chi$. It is built up along
each flow line as space falls, at a rate set by the square of the potential and by the new term. Along the flow, the
speed becomes

$$
u = \sqrt{2\Phi}\left(1 - \frac{\Phi}{2c^2} + \frac{\psi}{2\Phi c^2}\right)
$$

where $\psi$ is the new term. The first two parts are model 2.2's shortcut, and the third is the other body's part.
The correction also has a small sideways part, which no change of speed could supply.

??? derivation "Working out the correction"
    General relativity for bodies at rest, to the first order beyond Newton, is

    $$
    ds^2 = -A\,c^2\,dt^2 + B\,\delta_{ij}\,dx^i\,dx^j,
    \qquad A = 1 - \frac{2\Phi}{c^2} + \frac{2\Phi^2}{c^4} - \frac{2\psi}{c^4},
    \qquad B = 1 + \frac{2\Phi}{c^2}
    $$

    This is the metric of [Deriving Curved Space](deriving-curved-space.md) with one more term, $\psi$, which that
    page left out:

    $$
    \psi = -\sum_k \frac{GM_k}{d_k}\sum_{j \ne k}\frac{GM_j}{d_{kj}}
    $$

    Here $d_k$ is the distance to body $k$, and $d_{kj}$ is the distance between bodies $k$ and $j$. It is each body's
    potential multiplied by the other bodies' potential at that body. With one body it is zero.

    Change the time as before, $T = t + W(\mathbf x)/c^2$. The clocks moving with space keep the time $T$, with nothing
    left over, when

    $$
    |\nabla W|^2 = \frac{c^2 B\,(1 - A)}{A} = 2\Phi + \frac{6\Phi^2 + 2\psi}{c^2}
    $$

    and the flow is then $\mathbf u = -\nabla W / B$. Write $W = S + \chi/c^2$, where $S$ is the potential flow's own
    function, with $|\nabla S|^2 = 2\Phi$. Then $\chi$, the correction, obeys

    $$
    \mathbf u \cdot \nabla \chi = -\left(3\Phi^2 + \psi\right)
    $$

    So $\chi$ is built up along each flow line: it changes at the rate $3\Phi^2 + \psi$ as space falls along the line.
    Space is stretched as in model 2.2, with $\nabla W$ in place of $\nabla S$.

    Along the flow, this makes the speed

    $$
    u = \sqrt{2\Phi}\left(1 - \frac{\Phi}{2c^2} + \frac{\psi}{2\Phi c^2}\right)
    $$

    The first two terms are model 2.2's shortcut. The third is the other body's part, and the sideways part of
    $\nabla\chi$ is extra again.

One choice has to be made. The correction can be counted along each flow line from far away, where the falling
clocks start, or from the body, where they arrive. Counted from far away it blows up all along the line between
the bodies, because the flow lines that arrive there have first passed close to the other body. Counted from the
body it is smooth throughout that body's own region. The flow's own $S$ is counted from the body, and so is the
correction.

## How large it is

Round two bodies of the Sun's mass, 200,000 km apart, the correction to the flow is about 80 to 140 metres a
second, where the flow is between 2,200 and 2,500 kilometres a second. That is 4 to 6 parts in 100,000. In a body's
own region it points back along the flow to within 2° to 7°.

## The test

The failed test is a mass at 3,000 km/s passing those two bodies. It is run again here in three forms: model 2.2,
general relativity written exactly in the flow's time (whose clocks are not slowed only by their speed), and model
2.3.

| A mass at 3,000 km/s past two equal bodies | Staying on one side of the seam | Across the middle |
| --- | --- | --- |
| Model 2.2 | 9.0 km | 21 km |
| General relativity written exactly in the flow's time | 92 m | 152 m |
| Model 2.3 | 94 m | 160 m |

*(Each figure is the furthest the mass gets from general relativity's path, at a step of 0.05 seconds by the
midpoint rule. At steps of 0.2 and 0.1
seconds model 2.2 gives 8.7 km and 8.9 km on one side, and 19 km and 21 km across. The second row is the same
spacetime as general relativity's, so what it is out by is the step's error, and it falls four times each time the
step is halved. Model 2.3 falls with it: 1,477 m, 371 m and 94 m on one side, and 2,252 m, 597 m and 160 m across.
With the correction's grids twice as coarse it gives 109 m and 136 m.)*

- **The failure goes.** The mass ends 94 m from general relativity's path, where model 2.2 ends 9.0 km from it.
  The 94 m is the step's error: general relativity written exactly in the flow's time is 92 m out at the same step.
- **Crossing the seam makes no difference.** The mass that crosses ends 160 m out, against 152 m for the exact
  form.
- **Light stays on general relativity's path.** Light sent past the same bodies, alongside the line that joins them
  and a fifth of their separation from it, stays within 2.4 m of general relativity's path with model 2.3, which is
  the step's error. With model 2.2 it stays within 21 m.

## The tests model 2.2 passed

Two of model 2.2's tests with light are run again with the correction in, from [Curved Space](curved-space.md).

| Test | Model 2.2 | Model 2.3 | General relativity |
| --- | --- | --- | --- |
| Lunar laser ranging: the term that follows the Moon's angle from the Sun | +9.59 mm | +9.59 mm | +9.59 mm |
| Light past Jupiter at 1 Jupiter radius: the bending with both bodies, less each alone | +0.35 µas | +0.35 µas | +0.35 µas |
| The same at 10 Jupiter radii | −0.005 µas | −0.005 µas | −0.015 µas |

*(The lunar ranging figures are the same to a hundredth of a millimetre with the line to the Moon cut into 400
pieces and into 800, and with the correction's grids twice as coarse. The figures for light past Jupiter are at half
the step of studies/lapse_two_bodies.py. At that study's own step general relativity gives +0.33 µas at 1 Jupiter radius, and
the two models are unchanged. Model 2.3 is the same at both grids. µas stands for microarcseconds.)*

The correction changes neither. Both are tests with light, where it matters only at the order beyond the one Part
2 works to.

The scorecard's other tests are run again as well, with both models.

| Test | Model 2.2 | Model 2.3 |
| --- | --- | --- |
| How fast space falls at the Earth's surface, with the Sun held 1 AU away, against Newton's $g$ | within 2 × 10⁻⁷ m/s² | within 8 × 10⁻⁷ m/s² |
| A clock on the equator and a clock in GPS orbit, over a day, against general relativity | rates within 7 parts in 10¹⁸ | rates within 1 part in 10¹⁸ |
| Six orbits round two black holes 1 AU apart, each crossing the seam twice an orbit, against Newton's orbits | within 0.0004° an orbit | within 0.0004° an orbit |
| The faller's clock across the inside of the [hollow sphere](hollow-sphere.md), against general relativity | 0.47% longer | 0.45% longer |

Model 2.3 passes all four, as model 2.2 does. The orbits' 0.0004° is the simulation's step, and at twice the step it
is four times as large. The hollow sphere is a single body, where the correction is a formula and needs no grids.

### One figure that has not settled

The first row needs a caution. Model 2.3's figure there changes as the correction's grids are made finer, and it
does not settle. It is 4, 1 and 8 × 10⁻⁷ m/s² at three grids, each twice as fine as the one before. All three are
far inside Newton's level, where model 2.B failed by 0.54 m/s², so the test is passed.

What is not shown is the improvement that the correction should bring there. A ball let go at the Earth's surface
falls a steady 1 × 10⁻⁷ m/s² from general relativity's figure with model 2.2, which is the piece that model 2.2
leaves out. With model 2.3 it should fall closer. It falls 1, 2 and 5 × 10⁻⁷ m/s² from general relativity's figure
at the three grids. So close to the lighter of two very unequal bodies, the correction is read from its grids too
roughly to give the fall of a slow mass.

The tests above do not depend on this. The fast mass passes two equal bodies, where the grids are fine enough, and
light is affected by the correction only at the order beyond the one Part 2 works to.

## What it costs

Model 2.2 needs nothing beyond the flow. Model 2.3 needs the correction worked out beforehand, by following a flow
line down to its body from every point of a grid. The grids are laid round each body, evenly spaced in angle and in
the logarithm of distance, so that they are fine close to a body and coarse far away. For two equal bodies that
takes a few minutes, and for very unequal ones, such as the Sun and the Earth, about twenty.

It is built for two bodies, and the pages after this one use model 2.2 unless they say otherwise.

## Where it comes back

- **[Where a Seam Can Be](../seams/where.md#with-the-flow-corrected)** shows that with this correction the seam
  between two bodies can be put anywhere, which model 2.2 does not allow.
- **[One Potential](../part3/one-potential.md#the-flows-corrections)** has the same correction for moving bodies,
  as the second of model 3.3's three.

*The code: engine/corrected.py (the model), studies/corrected_flow.py (the masses, lunar ranging and light past
Jupiter; about an hour and a half), studies/seam_unit_lapse.py (the light past two equal bodies, and the correction's
size), studies/part2_scorecard.py (the scorecard's other tests, with models 2.2 and 2.3; about an hour).*

!!! example "Going further"
    - [References: beyond Newton](../references/references.md#general-relativity-beyond-newton-the-references-the-models-are-checked-against): the standard first post-Newtonian metric.
