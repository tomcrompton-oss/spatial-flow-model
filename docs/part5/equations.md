# The Equations Behind the Waves

!!! abstract "Key points"
    - A wave through the plane is exactly a flow of flat space. A wave across the plane needs one more term, which is space's own metric.
    - The trace-free part of Einstein's evolution equation gives a wave equation for space, and its far solution is the quadrupole formula.
    - The Burke–Thorne potential enters the flow through Bernoulli's equation.

!!! note "Reader's note"
    This page gives the mathematics behind [Part 5](index.md), under the same headings. It is one of the most technical pages
    in the main text, and nothing later depends on it. The results and the players are all on the previous page.

## A wave is a flow of space

In general relativity a plane wave travelling along $z$, straight through the $(x, y)$ plane, has a strain $h$ with
two polarizations, $h_+$ and $h_\times$. General relativity usually writes a wave in coordinates called
transverse-traceless, or TT, in which free particles keep fixed coordinates. Measuring distances properly instead,
with coordinates $X$ and $Y$ that are the real distances from the centre, the wave becomes, to first order in $h$,

$$
ds^2 = -c^2 dt^2 + |d\mathbf X - \mathbf u\,dt|^2, \qquad
\mathbf u = \tfrac12\left(\dot h_+ X + \dot h_\times Y,\; \dot h_\times X - \dot h_+ Y\right)
$$

This is the flow model's form exactly: flat space, flowing at $\mathbf u$, with clocks slowed only by their speed
through it. The flow is a shear. It has no curl and no divergence.

## A wave travelling across the plane

A wave travelling within the plane, written the same way, is

$$
ds^2 = -c^2 dt^2 + dN^2 + \left(dM - \tfrac12 \dot h M\,dt + \tfrac{1}{2c} \dot h M\,dN\right)^2
$$

with $N$ the distance along the wave and $M$ the distance across it. The first two terms in the bracket are a flow,
$\mathbf u = \tfrac12 \dot h\,(\mathbf m\cdot\mathbf X)\,\mathbf m$, where $\mathbf m$ is the unit vector across the
wave. The last term is not a flow. It curves space, by how fast the flow changes along the wave, and flat space
cannot hold it. That is why model 5.A fails for light ([Wave Flow in Flat Space](../appendix-b/wave-flow.md)).

With the clocks as before and the same flow, the last term is space's metric,

$$
\gamma = \delta + a\,(\mathbf n\mathbf m + \mathbf m\mathbf n) + a^2\,\mathbf n\mathbf n, \qquad a = \frac{\dot h\,(\mathbf m\cdot\mathbf X)}{2c}
$$

where $\mathbf n$ is the unit vector along the wave and $\delta$ is flat space. With this $\gamma$ the wave is held
exactly, as the one through the plane is. The table on the previous page compares the two.

## Where waves come from

The model is general relativity in the time of observers falling freely with the flow. Their clocks tick at the same
rate everywhere, and everything else is in the flow $\mathbf u$ and in space's metric $\gamma$. Einstein's equations
then say how space evolves:

$$
\frac{\partial\gamma_{ij}}{\partial t} = -2K_{ij} - (D_i u_j + D_j u_i)
$$

Here $K_{ij}$ is the rate at which space is being stretched, and $D_i$ is the slope taken in curved space. A second
equation says how $K$ changes. The model already uses Einstein's constraints, which are the conditions that set the
shape of space in Part 2 and the flow's corrections in Part 3, and it uses part of the second equation. What is left
is the trace-free part, and that is where waves live.

Far from the bodies, write $\gamma = \delta + h$ and keep what is first order in the wave. Then take the part of $h$
that is transverse and trace-free (TT), which is the part a wave carries. Two things drop out:

- **The flow.** It enters only as $D_i u_j + D_j u_i$, which is a gradient, and a gradient has no TT part. However
  the flow moves near the bodies, the waves see only space.
- Anything proportional to $\delta_{ij}$.

What is left is a wave equation for space,

$$
\frac{1}{c^2}\frac{\partial^2 h^{TT}}{\partial t^2} - \nabla^2 h^{TT} = \frac{16\pi G}{c^4}\,\tau^{TT}
$$

Its waves travel at $c$. Its source $\tau$ is the bodies' momentum flux together with the gravitational field's own
stress. The equation is solved with the delay that light takes to arrive,

$$
h_{ij}(t, \mathbf x) = \frac{4G}{c^4}\int \frac{\tau_{ij}(t - |\mathbf x - \mathbf x'|/c,\ \mathbf x')}{|\mathbf x - \mathbf x'|}\,d^3x'
$$

and far away, at a distance $D$, this is the quadrupole formula,

$$
h^{TT} = \frac{2G}{c^4 D}\,\ddot Q^{TT}(t - D/c)
$$

with $Q$ the binary's quadrupole moment, which measures how its mass is spread out.

Solved numerically for a circular binary, the source integrated over all space gives $\tfrac12\ddot Q$, as
conservation requires, to $10^{-6}$. The solution far away gives the quadrupole formula to its next order. Seen along
the binary's axis, the next correction is of size $(v/c)^2$. Seen edge on, for unequal masses, it is of size $v/c$,
and it comes from the next term in the source after the quadrupole, which is called the octupole.

## Losing energy through the flow

At leading order, general relativity's radiation reaction is the Burke–Thorne potential,

$$
\Phi_{RR} = \frac{G}{5c^5}\,x_i x_j\,Q^{(5)}_{ij}
$$

where $Q^{(5)}$ is the fifth time derivative of the quadrupole moment.

In flowing space, space itself accelerates by Bernoulli's equation, $\tfrac12|\mathbf u|^2 - \partial S/\partial t =
\Phi$, with $\mathbf u = -\nabla S$. Anything moving through a flow without curl then accelerates at $\nabla\Phi$,
whatever its speed through the space. So take the reaction's potential away from $\Phi$, and the flow changes by a
little,

$$
\delta\mathbf u = -\nabla\delta S, \qquad \frac{\partial\,\delta S}{\partial t} + \mathbf u\cdot\nabla\delta S = \Phi_{RR}
$$

and everything in the flow feels $-\nabla\Phi_{RR}$. Round a heavy body, for a light one on a nearly circular orbit,
the change is one radial profile for every orbit.

Peters' rate is the standard formula for how fast a circular orbit shrinks as it radiates (Peters, 1964). Peters and
Mathews gave the matching formulas for the energy and angular momentum that an eccentric orbit loses.

## A binary

The model's two-body motion is general relativity's first post-Newtonian motion, which is the technical name for the
first order beyond Newton. Its equations are the Einstein–Infeld–Hoffmann equations, EIH for short
(see [Moving With Its Own Space](../part4/moving-with-its-own-space.md)). Bernoulli's equation holds for that flow
too, so a body moving with its space feels $-\nabla\Phi_{RR}$ at itself, whatever the masses. The binary on the
previous page moves by EIH plus the reaction.

## What is left, in more detail

- **The waves' next order.** The difference between general relativity's $(1 - 2.9x)$ and the model's $(1 + 1.5x)$
  comes from the source beyond its quadrupole and from the reaction's next terms. The source's next terms are called
  the octupole and the current quadrupole, and the quadrupole has corrections of its own.
- **Space near the bodies.** The model's own second-order terms, which come from the flow, differ from Newton's
  field stress point by point. They cannot change the far wave, because conservation fixes its source integral. They
  do set space's TT part near the bodies, at second post-Newtonian order.

*The code: engine/radiation.py, engine/wave_source.py and engine/metric.py (WaveSpacetime); the studies
binary_waves.py, grav_wave_curved.py, wave_source.py, flow_reaction.py and binary_inspiral.py.*

!!! example "Going further"
    - [References: gravitational waves](../appendix-c/references.md#gravitational-waves): the quadrupole formula, Peters and Mathews, and the Burke–Thorne potential.
    - [The Model, Step by Step](../conclusion/step-by-step.md): where step 5.1 sits among the others.
