# Where Waves Come From

!!! abstract "Key points"
    - A piece of Einstein's equations that the model has not used until now is a wave equation for the shape of space. The flow near the bodies drops out of it.
    - Far away its solution is the quadrupole formula, the standard formula for a binary's waves.
    - Half of a circular binary's wave comes from the bodies' motion, and half from the stress in the field between them.

## Where we are

[The last page](a-wave-is-a-flow-of-space.md) showed that the model's space can hold a gravitational wave travelling
in any direction. This page asks what makes the waves, and what their source is.

## Space's own wave equation

The model is general relativity written in the time of observers who fall freely with the flow. Einstein's equations,
written that way, say two kinds of thing. Some of them are conditions that space and the flow must meet at every
moment. The model has used those already: they set the shape of space in Part 2 and the flow's corrections in Part 3.
The rest say how the shape of space changes from one moment to the next, and one piece of those has not been used
until now. That piece is where waves live.

Far from the bodies, that piece becomes a wave equation for the shape of space. Its ripples travel at the speed of
light. Two things about it are worth knowing.

- **The flow near the bodies drops out.** However the flow moves near the bodies, it adds nothing to the wave that
  leaves them.
- **The wave has two sources.** One is the motion of the bodies. The other is the stress in the gravitational field
  between them.

Far away, the solution is the standard formula for the waves a pair of bodies sends out, which is called the
*quadrupole formula*. It says that the strain is set by how quickly the pair's arrangement of mass is changing, and
that it weakens in inverse proportion to the distance from the pair.

The model's equation was also solved numerically for a binary on a circular orbit. The source, added up over all of
space, comes to the value that the conservation of energy and momentum requires, to 1 part in a million. Far away
the solution gives the quadrupole formula, and the next corrections to it as well. Half of the wave of a circular
binary comes from the bodies' motion, and **the other half comes from the stress in the field between them.**

??? derivation "The wave equation for space, and the quadrupole formula"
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


## The waves travelling outward

Seen across the binary's own plane, its waves wind outward as two spiral arms: space stretched across the way the
wave travels (red) and squeezed (blue), each arm leaving the binary twice an orbit, moving out at $c$ and fading as
$1/r$. Rings of free particles sit at one and two wavelengths out, in two directions, each moved by the model in its
own patch of the outgoing wave (a plane wave there, held exactly with curved space, as on [the last page](a-wave-is-a-flow-of-space.md)). The further rings
stretch half as much, and later; the rings at 135° stretch when the arms reach them.

<iframe src="../../viewer/index.html?player&run=../runs/binaryOutgoing/binaryOutgoing.full.json" width="100%" height="600" loading="lazy" title="A binary's waves travelling outward across its plane"></iframe>

*Press Play: two 1.4 solar-mass bodies 100 km apart (the dot at the centre), their waves at 194 Hz (wavelength 1,545
km) over eight wave periods, with the strain scaled up so the nearer rings stretch by about a quarter. Within half
a wavelength of the binary the waves haven't fully formed (the near zone), so there the arms fade out towards the
centre.*
[Open full screen](../../viewer/index.html?run=../runs/binaryOutgoing/binaryOutgoing.full.json){ target=_blank }


## What this page found

The model's own equations give the waves a binary sends out, and their source has two halves: the bodies' motion,
and the stress in the field between them. Waves carry energy away, so the orbit must lose it. The next page asks how,
when gravity is only space moving.

*The code: engine/wave_source.py and engine/radiation.py. The studies: wave_source.py (the source summed over space,
and the solution far away) and binary_outgoing.py (the waves travelling outward, for the player).*
