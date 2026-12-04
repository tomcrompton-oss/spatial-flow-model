# The Flow Corrected

!!! abstract "Key points"
    - Model 2.3 adds one small correction to the flow, so that clocks moving with space keep the time to the first order beyond Newton.
    - With it, a fast mass passing two bodies follows general relativity's path to within the run's own error, where model 2.2 was 9 km out.
    - The correction has to be worked out along every flow line and kept on a grid, and only this one test has been run again with it.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Orders of Approximation](../appendix-d/orders.md): what "to the first order beyond Newton" means.
    - [Checking a Simulation](../appendix-d/checking-a-simulation.md): why a result is run again at half the step.

[Curved Space](curved-space.md) passes every test with light and with clocks. It fails one test with a fast mass,
which the [scorecard](conclusion.md#the-scorecard) lists last. This page finds what model 2.2 leaves out, puts it
in, and runs that test again. The result is model 2.3.

!!! note "Reader's note"
    This page is mathematical in its middle section. The result is that the flow gains a correction of a few parts
    in 100,000, which changes its direction slightly as well as its speed.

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
| Model 2.3 | 127 m | 544 m |

*(Furthest from general relativity's path, at a step of 0.05 seconds by the midpoint rule. Model 2.2 gives 8.7 km
and 19 km at a step of 0.2 seconds, which are the figures quoted on other pages, and 8.9 km and 21 km at 0.1
seconds. The second row falls four times each time the step is halved, so it is the step's own error. The
correction is kept on a grid 0.02 of the bodies' separation apart. With the grid twice as coarse the third row is
560 m and 969 m.)*

- **On one side of the seam the failure goes.** The mass ends 127 m from general relativity's path, where model
  2.2 ends 9.0 km from it. Most of the 127 m is the step's error, and the rest is the grid's, which fell from about
  470 m to about 35 m when the grid was made twice as fine.
- **Across the seam about 400 m is left,** beyond the step's error. It halved when the grid was made twice as
  fine, so some of it is the grid. The rest may come from the crossing, because the seam is still placed where the
  uncorrected flows agree. That has not been checked.
- **Light is unchanged.** Light passing the same bodies stays within 2.4 m of general relativity's path with model
  2.3, which is the step's error. With model 2.2 it stays within 21 m.

## What it costs

Model 2.2 needs nothing beyond the flow. Model 2.3 needs the correction worked out beforehand, by following a flow
line from every point of a grid down to its body, and the grid's coarseness then limits how well the model does.
That is the heaviest calculation in Part 2.

For that reason the other tests on the scorecard have not been run again with model 2.3. They are tests with light
and with clocks, which model 2.2 already passes, and the pages after this one use model 2.2 unless they say
otherwise.

## Where it comes back

- **[Where a Seam Can Be](../seams/where.md#with-the-flow-corrected)** shows that with this correction the seam
  between two bodies can be put anywhere, which model 2.2 does not allow.
- **[One Potential](../part3/one-potential.md#the-flows-corrections)** has the same correction for moving bodies,
  as the second of model 3.3's three.

*The code: studies/seam_unit_lapse.py (the correction, the light and the masses; the correction's grid is set by
UNIT_SPACING, and the run takes about fifty minutes).*

!!! example "Going further"
    - [Deriving Curved Space](deriving-curved-space.md): the derivation this page finishes.
    - [Crossing a Seam](../seams/crossing.md#paths-crossing): the test this page runs again, with model 2.2.
    - [References: beyond Newton](../appendix-c/references.md#general-relativity-beyond-newton-the-references-the-models-are-checked-against): the standard first post-Newtonian metric.
