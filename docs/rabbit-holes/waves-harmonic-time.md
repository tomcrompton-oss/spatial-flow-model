# The Waves and Harmonic Time

*One of the pages of [Two Flows at Once](superposition.md), which says what the streams and waves are.*

!!! abstract "Key points"
    - The two waves are measured against one clock, the clocks held still. For bodies at rest that clock gives general relativity's harmonic time, so the waves are drawn on harmonic time.
    - The fringes, and so the seams, lie where the two streams' clocks differ by fixed amounts. Harmonic time cancels out of them.
    - A flow's own time is never harmonic near a body, because the clocks that keep it crowd together as they fall. A stream's density grows along each falling clock at exactly the rate by which the flow's time fails the harmonic rule.
    - For one body, harmonic time is the average of the inward flow's time and the outward flow's. Added as waves, the two streams make the standing wave of [Streams That Cross](crossing-streams.md), which carries no space in or out.
    - None of this fixes the waves' constant, and like the rest of the wave picture it has been worked out only for bodies at rest.

This page is worked out from the equations of [The Streams as Waves](waves-equation.md). Nothing on it has been run.

## The question

General relativity's results for several bodies are usually written in harmonic coordinates
([Harmonic Coordinates](../explanatory-notes/harmonic-coordinates.md)). They have one time for all the bodies and no
seams, and in them the pulls of separate bodies add. The waves of Two Flows at Once also do away with seams, and they
also add. This page asks whether the two are connected. They are, and the connection is in the time.

## One clock for both waves

[The Streams as Waves](waves-equation.md#the-phase) found that a stream's phase is a time. The phase $S$, divided by
$c^2$, is how far the clocks that fall with the stream have run ahead of the clocks held still. Each stream has its
own falling clocks and so its own phase, but both phases are counted from the same clocks held still.

For bodies at rest, the time of the clocks held still is the static time $t$
([Clocks and Coordinates](../explanatory-notes/clocks-and-coordinates.md)), and that is general relativity's
harmonic time. The rule for a harmonic time is that it obeys the wave equation, and the static time does so simply:
nothing changes with it, and nothing in the metric joins time to space. So the two waves' phases are the two flows'
times, each written as its lead over one harmonic time. Both stand still in that time, because a thing that falls from
rest far away has no energy to spare. The shared clock is what makes the two streams into one steady pattern.

The seam picture needs no shared clock. It keeps one flow's time in each region, and the seam is where it changes
from one to the other.

The fringes lie where the two waves are in step. That is where the difference of their phases, $S_1 - S_2$, takes one
of a set of fixed values, and harmonic time cancels out of the difference. So the clock that the waves are drawn on
does not decide where a seam can go. The seams are fixed by the two flows' clocks alone, as they are in the main line
of the site.

## Why a flow's time is not harmonic

Harmonic time and a flow's time differ in one way, and the streams turn out to measure it.

Take a small ball of the clocks that fall with a flow. As they fall towards a body their paths converge, and the
ball shrinks. A time kept by freely falling clocks, like the flow's, obeys the wave equation only where such a ball
keeps its size. So the flow's time fails the harmonic rule, by exactly the rate at which the ball shrinks.

A stream's density measures the same shrinking. The density is the number of falling clocks in a cubic metre
([Two Flows at Once](superposition.md#one-body-a-stream)). As a ball of them shrinks, the same clocks are packed into
less room. So, following one falling clock, the density grows at exactly the rate at which the ball round it shrinks.

Put together, a stream's density grows along each falling clock at exactly the rate by which its flow's time fails
the harmonic rule. A stream whose density stayed the same along each falling clock would need a harmonic time. The
flow's time is not harmonic, so the stream needs its density. Round one body both rates are
$\tfrac32\sqrt{2GM/r^3}$, and that is where the density's fall with distance, as the power $-\tfrac32$, comes from.

## Both flows at once, in and out

Round one body there are two flows of the Gullstrand–Painlevé kind. In one, space falls in, which is the black hole's
description. In the other, space flows out, which is the white hole's ([White Holes](../part1/white-holes.md)).
Their times are the static time plus and minus the same offset, exactly. So for one body at rest, harmonic time is
exactly the average of the two flows' times.

The waves say the same. [Streams That Cross](crossing-streams.md#the-two-streams-as-waves) adds the wave of the inward
stream to the same wave run backwards, and gets one wave that stands still. It carries no space in or out, so it
describes space at rest, and the clocks it goes with are the clocks held still. For one body, harmonic time is the time
of the two streams kept at once, one in and one out, with nothing moving on balance.

## The working, for those who want it

Write $\Box$ for the wave operator of the spacetime, and take $c = 1$. For a time $T$ kept by freely falling clocks,
$\Box T$ is minus the rate at which a small ball of those clocks grows, counted in the clocks' own time. For one body's
flow, in which space is flat and the falling clocks keep the flow's time, this is exactly

$$
\Box T = -\nabla\cdot\mathbf u
$$

which is positive where space falls in. Keeping the amount of space in a stream that stands still,
$\nabla\cdot(\rho\,\mathbf u) = 0$, says that along a falling clock the density changes as
$d\ln\rho/d\tau = -\nabla\cdot\mathbf u$. So

$$
\frac{d\ln\rho}{d\tau} = \Box T
$$

exactly. Round one body both are $\tfrac32\sqrt{2GM/r^3}$.

In the notation of The Streams as Waves, with $c$ put back, the flow's time is $T = t + S/c^2$, with $t$ harmonic and
$\mathbf u = -\nabla S$. So $\Box T$ is $\nabla^2 S/c^2$ to the first order. The imaginary part of that page's wave
equation, $\nabla\cdot(\rho\nabla S) = 0$, is the same statement: it balances the Laplacian of the phase against the
change of the density along the flow.

That wave equation is the slow form of $\Box\psi = (mc/\hbar)^2\psi$, which is built on the same $\Box$ as the harmonic
rule. A stream is $\psi = \sqrt\rho\,e^{-imc^2T/\hbar}$, and the imaginary part of the equation says exactly that
$\nabla_\mu(\rho\,\nabla^\mu T) = 0$, which is the balance above. Taking out the factor $e^{-imc^2t/\hbar}$, which
ticks with harmonic time, leaves $\sqrt\rho\,e^{-imS/\hbar}$, the wave of The Streams as Waves with its constant set
to $\hbar/m$. A harmonic coordinate solves the same equation with no mass, $\Box x = 0$. It is used as a label, and it
has no density to carry.

## What this does not give

- **The waves' constant.** None of this fixes the constant that sets the wavelength
  ([How Long Is the Wave?](waves-wavelength.md)).
- **The rest of harmonic coordinates.** Their radius, which round one body is shorter than the flow's by $GM/c^2$,
  plays no part. The connection is in the time alone.
- **Moving bodies.** The waves have been worked out only for bodies at rest. For moving bodies there is no static
  time, and the waves would need a common clock that no stream owns. Harmonic time is the natural choice, since it is
  the static time when the bodies are at rest, but whether the waves stay simple in it has not been tried.

*This page has no code of its own. The standing wave it uses is checked in studies/crossing_streams.py, for
[Streams That Cross](crossing-streams.md).*
