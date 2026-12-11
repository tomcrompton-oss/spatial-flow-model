# Part 5 – Gravitational Waves

!!! abstract "Key points"
    - A gravitational wave is a flow of space, and for a wave crossing the plane, space curved by how that flow varies.
    - Space's own wave equation gives the standard formula for the waves a binary sends out.
    - With general relativity's radiation reaction put into the flow, the Hulse–Taylor pulsar's orbit shrinks at general relativity's rate.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Energy and Momentum](../explanatory-notes/energy-and-momentum.md): the quantities that are kept, and why.
    - [Units, Angles and Small Numbers](../explanatory-notes/units.md): seconds of arc, light-seconds and "parts in 10⁸".

## Where we are

Part 4 ended with bodies that move each other as general relativity's do, to the first order beyond Newton. Nothing
in Parts 1 to 4 lets those bodies lose energy. Real pairs of stars do lose it. They send out gravitational waves and
slowly spiral together.

A gravitational wave is a ripple in spacetime, travelling at the speed of light. In flowing space it is space itself
that ripples. This part asks four questions of the model:

1. Can it hold a gravitational wave at all, travelling in any direction?
2. Where do waves come from? What makes them, and what is their source?
3. How does a body lose the energy its waves carry away, if gravity is only space moving?
4. Does a binary moving by the model's own rules lose energy at general relativity's rate, which is the rate the
   Hulse–Taylor pulsar measures?

The answer to each is yes, as far as the model is built to go. It has the simplest kind of gravitational wave, on top
of motion that is right to the first order beyond Newton. What lies beyond that is set out at the end.

This page tells the story in words, pictures and players. The equations behind each section are in derivation
boxes, which stay shut unless you open them, and nothing later depends on them.

## A wave is a flow of space

Picture a ring of particles floating freely in space, and a gravitational wave passing straight through the ring. In
general relativity the wave stretches the ring along one direction while it squeezes it along the other. Half a
period later it does the reverse. The size of the stretch, as a fraction of the ring's width, is called the wave's
*strain* and is written $h$. For the waves that detectors on Earth pick up, $h$ is about $10^{-21}$.

In the flow model this wave is a flow of space, in flat space. Space flows outward along one direction and inward
along the other, faster further from the centre, and the flow reverses every half period. As much space flows in as
flows out, so space is not piled up anywhere, and the flow has no swirl. Free particles stay with their space, and so
a ring of them stretches and squeezes as the space does.

![A ring of free particles at five moments of one wave period. It starts as a circle, is stretched sideways a quarter of a period later, is a circle again at half a period, is stretched upwards at three quarters, and is a circle again after one period. Between the moments, arrows show space flowing out along one direction and in along the other](images/wavering.svg)

*A ring of free particles as a wave passes straight through the page, much exaggerated. The arrows show which way
space is flowing between one moment and the next.*

The model was tested against general relativity with a wave of strain $10^{-6}$. Free particles, particles that start
at rest, and light sent to a mirror and back all agree to about $10^{-5}$ of the wave's own effect.

??? derivation "The wave through the plane as a flow"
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

<iframe src="../viewer/index.html?player&run=../runs/gravWave/gravWave.full.json" width="100%" height="560" loading="lazy" title="Rings of free particles in a wave through the plane"></iframe>

*Three rings of free particles in a 100 Hz wave passing through the plane, exaggerated to $h = 0.2$: plus polarization
(left), cross (middle) and circular (right). Each moves with its space.*
[Open full screen](../viewer/index.html?run=../runs/gravWave/gravWave.full.json){ target=_blank }

## A wave travelling across the plane

The simulation works in a plane, and a wave can meet that plane in two ways. The wave above passes straight through
it, so the plane holds both of the directions the wave stretches. A wave can also travel along the plane, from left
to right. The plane then holds the direction the wave travels in and only one of the directions it stretches.

![Two panels. On the left, a plane seen at a slant with a ring lying in it, and a wave passing straight up through the plane. On the right, the plane seen face on with a wave travelling across it from left to right, and columns of particles that are spread apart in some columns and drawn together in others](images/wavedirections.svg)

*The two ways a wave can meet the plane. On the left it passes through the plane. On the right it travels across it.*

The second case is harder. Written as a flow of flat space, the wave across the plane moves slow things correctly,
but light that crosses it at an angle comes out wrong by up to half of the wave's effect. The reason is that this
wave also curves space, by an amount set by how fast the flow changes along the wave, and flat space cannot hold
that. The wave as a flow of flat space is model 5.A, and it is not kept for this wave.
[Wave Flow in Flat Space](../rabbit-holes/wave-flow.md) has the account.

In the model as it now stands, though, space is curved. [Curved Space](../part2/curved-space.md) set its shape round
the bodies in Part 2. With the same flow, the same clocks, and space curved by how the flow varies along the wave, the
wave across the plane is held as well as the wave through it:

| With a strain of $10^{-6}$, the error against general relativity | 5.A Flat flow | Flow and curved space | General relativity's usual form for a wave (a check) |
| --- | --- | --- | --- |
| Light to a mirror and back, at any angle, over 0.01 to 1 wavelength (as a fraction of the wave's effect) | 0.46 | $9 \times 10^{-6}$ | $5 \times 10^{-6}$ |
| Particles moving along the wave at up to 0.99 of the speed of light (as a fraction of the wave's effect) | 2.9 | $1.2 \times 10^{-6}$ | 0 |

The wave is still a flow of space. Space is curved by how that flow varies along the wave.

??? derivation "The wave across the plane, and the curved space it needs"
    A wave travelling within the plane, written the same way, is

    $$
    ds^2 = -c^2 dt^2 + dN^2 + \left(dM - \tfrac12 \dot h M\,dt + \tfrac{1}{2c} \dot h M\,dN\right)^2
    $$

    with $N$ the distance along the wave and $M$ the distance across it. The first two terms in the bracket are a flow,
    $\mathbf u = \tfrac12 \dot h\,(\mathbf m\cdot\mathbf X)\,\mathbf m$, where $\mathbf m$ is the unit vector across the
    wave. The last term is not a flow. It curves space, by how fast the flow changes along the wave, and flat space
    cannot hold it. That is why model 5.A fails for light ([Wave Flow in Flat Space](../rabbit-holes/wave-flow.md)).

    With the clocks as before and the same flow, the last term is space's metric,

    $$
    \gamma = \delta + a\,(\mathbf n\mathbf m + \mathbf m\mathbf n) + a^2\,\mathbf n\mathbf n, \qquad a = \frac{\dot h\,(\mathbf m\cdot\mathbf X)}{2c}
    $$

    where $\mathbf n$ is the unit vector along the wave and $\delta$ is flat space. With this $\gamma$ the wave is held
    exactly, as the one through the plane is. The table above compares the two.

## Where waves come from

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

## Losing energy through the flow

Waves carry energy away, so the orbit must lose it. In general relativity the waves act back on the bodies that make
them. This is called the *radiation reaction*. At its simplest it is a tiny extra gravitational potential, named
after Burke and Thorne, that changes as the orbit turns.

In flowing space nothing pushes on the bodies. They move with their space. But space itself is accelerated by the
potential, in the way a fluid is, and anything in the flow is accelerated with it. So the reaction can be put into
the flow: take the reaction's potential away from the potential that drives the flow, and the flow changes by a
little. Everything in the flow then feels the reaction. **The energy the waves carry off leaves through space's own
motion**, with no force on the bodies. For a light body on a nearly circular orbit round a heavy one, the change is
at most about $6 \times 10^{-7}$ of the flow.

??? derivation "The reaction put into the flow"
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

!!! note "Reader's note"
    The reaction's potential is taken from general relativity. It is not derived from the flow. What the model shows
    is that the reaction can be carried by the flow, and that a body moved by that flow then loses energy at the right
    rate.

The test is a body of 1 solar mass orbiting one of 10 solar masses. It is moved by the corrected flow, using the
model's own step and nothing else. Its loss of energy is compared with the quadrupole formula, and the shrinking of
its orbit is compared with the standard formula for that, which is Peters' rate (Peters, 1964).

| How deep in the field the orbit is ($GM/c^2r$) | Energy lost, against the quadrupole formula | Radius shrinking, against Peters' rate |
| --- | --- | --- |
| 0.004 | +0.60% | +1.31% |
| 0.002 | +0.30% | +0.62% |

Both differences halve when the orbit is twice as wide. That is the size of the first order beyond Newton, and it is
expected: the orbit here is general relativity's, while the two formulas assume Newton's orbit.

## A binary: the Hulse–Taylor pulsar

In 1974 Russell Hulse and Joseph Taylor found a pulsar, PSR B1913+16, in orbit with another neutron star. The two go
round each other every 7.75 hours, and the orbit is slowly shrinking. That shrinking was the first evidence that
gravitational waves carry energy away.

With two bodies of similar mass, each moves with the space round it, averaged over a small sphere. Part 4 showed that
this gives general relativity's motion to the first order beyond Newton
(see [Moving With Its Own Space](../part4/moving-with-its-own-space.md)). The reaction is carried by that flow too,
so each body feels it, whatever the masses. The binary then moves by Part 4's equations plus the reaction:

| Check | Result |
| --- | --- |
| The Hulse–Taylor pulsar: the rate at which the orbit's period shortens | $-2.40225 \times 10^{-12}$, which is **1.0000 ± 0.0001 of general relativity's rate for this orbit**. The observed rate is 0.9983 ± 0.0016 of general relativity's ([Weisberg and Huang, 2016](../references/references.md#measurements)) |
| An eccentric orbit, $e = 0.6$: the energy and angular momentum lost | Within 1.5% and 2.9% of the standard formulas (Peters and Mathews) at $GM/c^2a$ = 0.001 and 0.002. These differences are the size of the first order beyond Newton |
| Circular orbits, with $x = GM/c^2r$ from 0.001 to 0.01: how fast they shrink | Peters' rate × $(1 + kx)$, with $k$ between 1.37 and 1.48. This motion and this reaction predict 1.5 |

The 0.0001 is how much the result changes when the simulation's step is changed. The motion and the reaction
in this run are both general relativity's own equations. So the run shows that the simulation loses energy at the
right rate. It is not a separate test of the flow.

??? derivation "The binary's equations"
    The model's two-body motion is general relativity's first post-Newtonian motion, which is the technical name for the
    first order beyond Newton. Its equations are the Einstein–Infeld–Hoffmann equations, EIH for short
    (see [Moving With Its Own Space](../part4/moving-with-its-own-space.md)). Bernoulli's equation holds for that flow
    too, so a body moving with its space feels $-\nabla\Phi_{RR}$ at itself, whatever the masses. The binary on
    this page moves by EIH plus the reaction.

The binary below spirals in from 150 km apart. It is two neutron stars in their last 0.4 seconds. Beside it is a ring
of free particles in its waves. The ring is really far away along the binary's axis, and its stretching is
exaggerated so that the strain reaches 0.3. The stretching grows and quickens, which is the chirp a detector hears.

<iframe src="../viewer/index.html?player&run=../runs/binaryWaves/binaryWaves.full.json" width="100%" height="560" loading="lazy" title="A binary's inspiral and a ring in its waves"></iframe>

*This player is an illustration. It is not the run behind the table above. Press Play: two 1.4 solar-mass bodies spiralling in (blue and orange – the same spiral, so until it plays one hides
the other), and a ring of free particles in their waves (green, the strain scaled up). The binary here moves by
Newton plus the reaction; the model's own motion adds general relativity's corrections of the first order beyond Newton.*
[Open full screen](../viewer/index.html?run=../runs/binaryWaves/binaryWaves.full.json){ target=_blank }

## The waves travelling outward

Seen across the binary's own plane, its waves wind outward as two spiral arms: space stretched across the way the
wave travels (red) and squeezed (blue), each arm leaving the binary twice an orbit, moving out at $c$ and fading as
$1/r$. Rings of free particles sit at one and two wavelengths out, in two directions, each moved by the model in its
own patch of the outgoing wave (a plane wave there, held exactly with curved space, as above). The further rings
stretch half as much, and later; the rings at 135° stretch when the arms reach them.

<iframe src="../viewer/index.html?player&run=../runs/binaryOutgoing/binaryOutgoing.full.json" width="100%" height="600" loading="lazy" title="A binary's waves travelling outward across its plane"></iframe>

*Press Play: two 1.4 solar-mass bodies 100 km apart (the dot at the centre), their waves at 194 Hz (wavelength 1,545
km) over eight wave periods, with the strain scaled up so the nearer rings stretch by about a quarter. Within half
a wavelength of the binary the waves haven't fully formed (the near zone), so there the arms fade out towards the
centre.*
[Open full screen](../viewer/index.html?run=../runs/binaryOutgoing/binaryOutgoing.full.json){ target=_blank }

## The scorecard

| Question | Result |
| --- | --- |
| Can the model hold a wave passing through the plane? | ✅ It agrees with general relativity to about 10⁻⁵ of the wave's own effect |
| Can it hold a wave travelling across the plane? | ❌ With flat space, light is out by up to half of the effect. ✅ With curved space, it agrees to about 10⁻⁵ |
| Where do waves come from? | ✅ Space's own wave equation gives the quadrupole formula. The source, summed over all space, is right to 10⁻⁶ |
| Does a light body round a heavy one lose energy at the right rate? | ✅ Within 0.6% in energy and 1.3% in radius, which is the size of the first order beyond Newton |
| The Hulse–Taylor pulsar | ✅ 1.0000 ± 0.0001 of general relativity's rate. The motion and the reaction are both general relativity's own equations, so this tests the simulation |

## What is left

- **The waves' next order.** For circular orbits, general relativity's own rate is Peters' rate × $(1 - 2.9x)$, and
  the model's is Peters' rate × $(1 + 1.5x)$. The difference is the waves' own corrections of the first order beyond
  Newton. They come from finer detail in the source than the quadrupole formula uses, and from the next terms of the
  reaction. Neither the model nor general relativity's simplest reaction includes them.
- **Space near the bodies.** Near the bodies, the model's source differs from the usual one point by point, although
  the two add up to the same total. That cannot change the wave far away, but it does set the wave-like part of space
  near the bodies, at the second order beyond Newton. The model's space is built only to the first order so far.
- **Three dimensions.** The simulation works in a plane, so waves are followed only along the binary's axis and in
  its plane.

??? derivation "The first two in more detail"
    - **The waves' next order.** The difference between general relativity's $(1 - 2.9x)$ and the model's $(1 + 1.5x)$
      comes from the source beyond its quadrupole and from the reaction's next terms. The source's next terms are called
      the octupole and the current quadrupole, and the quadrupole has corrections of its own.
    - **Space near the bodies.** The model's own second-order terms, which come from the flow, differ from Newton's
      field stress point by point. They cannot change the far wave, because conservation fixes its source integral. They
      do set space's TT part near the bodies, at second post-Newtonian order.

*The code: engine/radiation.py, engine/wave_source.py and engine/metric.py (WaveSpacetime); the studies
binary_waves.py, grav_wave_curved.py, wave_source.py, flow_reaction.py and binary_inspiral.py.*

!!! example "Going further"
    - [References: gravitational waves](../references/references.md#gravitational-waves): the quadrupole formula, Peters and Mathews, and the Burke–Thorne potential.

!!! example "Going further"
    - [5.A Wave Flow in Flat Space](../rabbit-holes/wave-flow.md): why a wave across the plane needs curved space.
    - [References: gravitational waves](../references/references.md#gravitational-waves): the quadrupole formula, Peters and Mathews, and the Hulse–Taylor pulsar.
