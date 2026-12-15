# Part 5 – Gravitational Waves

!!! abstract "Key points"
    - A gravitational wave is a flow of space, and for a wave crossing the plane, space curved by how that flow varies.
    - Space's own wave equation gives the standard formula for the waves a binary sends out.
    - Carried as a field, the waves pull back on the bodies that make them, through the flow. The Hulse–Taylor pulsar's orbit then shrinks at general relativity's rate.
    - With the waves' next order carried too, a binary spirals in with general relativity's timing, to the first order beyond Newton.
    - At the second order beyond Newton, space built only from the flow is not enough: a binary's energy comes out as in a known approximation that leaves out part of space. The field the model carries holds exactly that part. Fed back into the space the bodies move in, it makes a binary's energy and the turning of its orbit general relativity's.
    - At that order the same part of the field has to go into the waves' source as well. With it there, the energy the waves carry away comes out as general relativity's, piece by piece, from the model's own parts.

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

The answer to each is yes, as far as the model is built to go. Its motion is right to the first order beyond Newton,
and its waves, carried as a field, are right to that order too. One order further, space built from the flow alone parts
from general relativity, and the field the model carries holds what is missing. Fed back, it brings the bodies'
motion back to general relativity's. That is set out near the end.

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
motion**, with no force on the bodies. Putting the reaction into the flow in this way is model 5.1. For a light body on a nearly circular orbit round a heavy one, the change is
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
    In this section the reaction's potential is taken from general relativity. It is not derived from the flow. What
    the section shows is that the reaction can be carried by the flow, and that a body moved by that flow then loses
    energy at the right rate. [Carrying the waves](#carrying-the-waves), further down, reads the potential from the
    waves themselves.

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
| Circular orbits, with $x = (GM\Omega/c^3)^{2/3}$ from 0.0005 to 0.01: how fast $x$ grows | Peters' rate × $(1 + kx)$, with $k$ between 1.33 and 1.49, and 1.497 as $x$ goes to 0. This motion and this reaction predict 1.5 |

The 0.0001 is how much the result changes when the simulation's step is changed. The motion and the reaction
in this run are both general relativity's own equations. So the run shows that the simulation loses energy at the
right rate. It is not a separate test of the flow. [Carrying the waves](#carrying-the-waves), further down, runs the
pulsar again with the reaction taken from the waves.

In the last row, $x$ is a measure of how deep the orbit is in the field, taken from how fast it turns. To the leading
order it is $GM/c^2r$. General relativity's own rate at this order is not $1 + 1.5x$ but $1 - 2.9x$. The difference
is the waves' own next order, which [The waves' next order](#the-waves-next-order) takes up.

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

## Carrying the waves

Everything so far has used formulas for the waves. The quadrupole formula gave their strength, and Burke and Thorne's
potential gave their pull on the bodies. The model's own wave equation can do both jobs, if it is solved as it stands
instead of being replaced by a formula. The waves are then carried as a field, which is model 5.2. The shape of space is worked out on a
grid, one frequency of the orbit at a time, with the bodies and the stress in the field between them as its source.
The waves are read off far away, and the same field is read again at the bodies to find its pull on them. Nothing
about the waves is put in.

The grid is three-dimensional. The field is split into patterns round the binary, called modes, and each mode is
solved along a line outward from the centre.

- **The waves far away.** For two 1.4 solar-mass bodies on a circle at $x = 0.01$, the carried waves' power is 0.996
  of the quadrupole formula's. The difference shrinks in step with $x$, and for wide orbits it is gone to 1 part in
  10,000. It comes from the binary's size against the wavelength, which is an effect of the next order.
- **Half of the wave comes from the stress in the field.** With that stress left out of the source, the wave is half as
  strong and carries a quarter of the power. So the grid confirms what the source's sum showed above.
- **The pull at the bodies.** The part of the field that does work on the bodies is a wave standing round them. The
  grid gives it from the same reading as the waves far away. Taken into the model, it is exactly Burke and Thorne's
  potential for point bodies, and the flow carries it to the bodies as before. So the reaction now comes from the
  waves themselves.
- **The balance.** Over an orbit, the energy and the angular momentum that this pull takes from the bodies equal what
  the waves carry off far away. For an orbit with an eccentricity of 0.6, the two agree to 4 parts in 10,000, and the
  difference halves when the orbit is twice as wide. For the Hulse–Taylor pulsar they agree to 1 part in a million.

The test of the whole chain is the Hulse–Taylor pulsar again. Its two bodies move by the model's own motion, and each
is pulled by the field at itself. The rate at which its period shortens is then **1.00002 of general relativity's
rate**. That agrees with the measured 0.9983 ± 0.0016 as well as general relativity does.

??? derivation "The field, and its pull at the bodies"
    The orbit repeats, so the source is a sum of harmonics, at whole multiples $n\Omega$ of the orbit's frequency.
    Each harmonic of each mode $(\ell, m)$ of the field obeys the wave equation at its own frequency,

    $$
    \nabla^2 h + k^2 h = -\frac{16\pi G}{c^4}\,\tau, \qquad k = \frac{n\Omega}{c}
    $$

    solved outward from the centre with a wave that only leaves at the edge. Far away each mode is
    $C\,h^{(1)}_\ell(kr)$, an outgoing wave of amplitude $C$, and the power the waves carry is a sum over the modes'
    $|C|^2$.

    The part of a field that does work on its source is half the outgoing field less the incoming one. For each mode
    this is $C\,j_\ell(kr)$, a standing wave that is smooth at the centre, with the same $C$. At the leading order
    three parts of the field pull: $A = \bar h^{00}$, with the bodies' mass as its source; $B = \bar h^{0i}$, with
    their momentum; and $D$, the even stretching of $\bar h^{ij}$. A change of the time and space coordinates takes
    $B$ and $D$ into the clocks' rate, and the pull becomes one potential,

    $$
    \Phi = -\frac{c^2}{2}\left[\frac12 A + \frac2c\,\frac{\partial\beta}{\partial t} + \frac{1}{2c^2}\,\mathbf x\cdot\ddot D\cdot\mathbf x\right],
    \qquad B = \nabla\beta
    $$

    For point bodies this is Burke and Thorne's potential exactly. The three parts enter it with weights
    $+\tfrac16$, $-\tfrac53$ and $+\tfrac52$. Only the parts that are trace-free are read. The trace parts, together
    with general relativity's products of them with Newton's potential, amount to a change of coordinates.

    The pulsar's period shortens at $dP/dt = -\tfrac32\,(P/E)\,dE/dt$, where $dE/dt$ is the work the field's pull does
    over an orbit. The field gives $-2.40211\times10^{-12}$, against general relativity's $-2.40206\times10^{-12}$ for
    the same orbit.

## The waves' next order

Everything above is right at the order of the quadrupole formula. The next order matters for the timing of an
inspiral. A detector follows a binary for thousands of orbits, and over that time a small error in the rate adds up to
whole orbits.

At the first order beyond Newton, general relativity's waves gain three new pieces. The carried field gives each of
them.

- **The odd harmonics.** When the two masses differ, the waves have parts at once and at three times the orbit's
  frequency, as well as at twice it. They come from finer detail in the source than the quadrupole formula uses. The
  field carries them from the same source as before, and their power is general relativity's share.
- **The main wave's correction.** The wave at twice the orbit's frequency is corrected by the bodies' own energies, by
  their momentum, and by the orbit's size at the first order beyond Newton. With the bodies' source written to that
  order, and the model's own orbit, the field gives general relativity's correction to 1 part in a million, for three
  different mass ratios.
- **The tail.** On its way out, the wave crosses the binary's own field and is scattered by it, which adds a little to
  its power. In the model the wave crosses the flowing space round the binary. That flowing space gives general
  relativity's tail to 8 parts in 10,000. Half of it comes from the flow carrying the wave along. Without that, only
  half is left.

At this order the model's space near the bodies is general relativity's, and so is its motion. So the first two pieces
could not have come out differently. They show that the field carries the waves correctly, not that the model agrees
with general relativity where it might not have. The tail is the model's own, since it comes from the flow far from
the bodies. The first place where the model could differ from general relativity is the order after this one, which
the next section takes up.

**The inspiral.** With these waves, a binary that moves by the model's own motion loses energy at the rate the waves
carry it away. Its orbit then shrinks as general relativity's does:

| How fast a circular orbit's $x$ grows, against Peters' rate | Two bodies of 1.4 solar masses | 1.4 and 0.35 solar masses |
| --- | --- | --- |
| General relativity, to this order | $1 - 2.899x + 4\pi x^{3/2}$ | $1 - 2.651x + 4\pi x^{3/2}$ |
| The model, with the carried waves | $1 - 2.903x$, with the tail | $1 - 2.655x$, with the tail |
| The model, with the quadrupole formula's reaction | $1 + 1.497x$ | $1 + 1.677x$ |

The terms in $x$ are found from orbits with $x$ from 0.0005 to 0.002, after the tail is taken away. They change by
less than 1 part in 10⁷ when the step is halved.

Over a whole inspiral, the counts of orbits show the same thing. Two 1.4 solar-mass bodies were followed from
$x = 0.005$ to $x = 0.02$, which is from about 830 km apart to about 210 km:

| Inspiral | Orbits |
| --- | --- |
| The model, with the carried waves | 11,052.4 |
| General relativity to this order, written in its two usual ways | 11,048.4 and 11,050.3 |
| The model, with the quadrupole formula's reaction | 10,794.4 |
| Peters' rate alone | 10,902.3 |

With the carried waves, the model's count agrees with general relativity's to 2 to 4 orbits in 11,000. General
relativity's own two ways of writing the rate differ by 2 orbits, because they differ at the order after this one.
With the quadrupole formula's reaction alone, the model falls 254 orbits short. The counts change by 0.3 orbits when
the step is halved.

??? derivation "The next order's flux, and the rate of the inspiral"
    For a circular orbit, with $\nu = m_1m_2/M^2$ and $x = (GM\Omega/c^3)^{2/3}$, general relativity's flux to this
    order is

    $$
    \frac{F}{F_N} = 1 + \left(-\frac{1247}{336} - \frac{35}{12}\nu\right)x + 4\pi x^{3/2}, \qquad
    F_N = \frac{32}{5}\frac{c^5}{G}\,\nu^2x^5
    $$

    Each harmonic of the wave is its own part of the flux:

    | Harmonic | Its share of the term in $x$ | What the field carries |
    | --- | --- | --- |
    | once the orbit's frequency | $(1 - 4\nu)\,\tfrac{25}{896}$ | Newton's source, retarded across the orbit |
    | three times | $(1 - 4\nu)\,\tfrac{1215}{896}$ | Newton's source, retarded across the orbit |
    | twice | $-\tfrac{107}{21} + \tfrac{55}{21}\nu$ | the bodies' energy and momentum, and the orbit, to the first order beyond Newton |
    | twice, at $x^{3/2}$ | $4\pi$ | the wave scattered by the binary's mass on its way out |

    The odd harmonics vanish for equal masses, because $1 - 4\nu$ is then zero. The term at twice the frequency comes
    in four parts. The orbit's size for a given frequency gives $-4 + \tfrac43\nu$, the bodies' energies give
    $1 - 5\nu$, the source's size against the wavelength gives $-\tfrac47(1 - 3\nu)$, and the bodies' momentum gives
    $-\tfrac{32}{21}(1 - 3\nu)$. The field gives each part separately.

    The tail comes from the wave's equation in the binary's field. Far out, a wave of frequency $\omega$ there carries
    more power than in flat space, by a factor of about $1 + \pi\epsilon$, with $\epsilon = 2GM\omega/c^3$. At twice
    the orbit's frequency that is $4\pi x^{3/2}$. In the model, the wave's equation is that of the flowing space round
    the binary's mass.

    The orbit's energy, to this order, is $E = -\tfrac12\mu c^2x\left[1 - \left(\tfrac34 + \tfrac{\nu}{12}\right)x\right]$.
    The orbit shrinks at $dx/dt = -F/(dE/dx)$, which gives

    $$
    \frac{dx}{dt} = \frac{64}{5}\frac{c^3\nu}{GM}\,x^5\left[1 - \left(\frac{743}{336} + \frac{11}{4}\nu\right)x + 4\pi x^{3/2}\right]
    $$

    The number of orbits from $x_0$ to $x_1$ is the sum of $\Omega/2\pi$ over that time.

## The second order

At the second order beyond Newton, general relativity's space near two bodies gains a new part. It comes from the
gravitational field's own stress, the pull of the field on itself in the space between the bodies. This part changes
the shape of space in a way that no choice of coordinates can undo. The model's space is built from its flow, through
the stretch across the flow and the constraints, and the flow does not make this part. So this is where the model, as
Parts 2 to 4 built it, could first part from general relativity.

**Space without it.** Space that lacks this part is known in general relativity. It is the approximation of
Isenberg, Wilson and Mathews, in which space is a rescaled flat space. It agrees with general relativity to the first
order beyond Newton and departs from it at the second. Taking the model's space from its flow alone gives the same
dynamics at this order. For two bodies on a circle, the difference shows in the orbit's energy at a given frequency:

| A circle's energy, $E = -\tfrac12\mu c^2x\,[1 + e_1x + e_2x^2]$ | $e_2$ | Two equal masses |
| --- | --- | --- |
| General relativity | $-\tfrac{27}{8} + \tfrac{19}{8}\nu - \tfrac{1}{24}\nu^2$ | $-2.784$ |
| The model, with space from its flow alone | $-\tfrac{27}{8} + \tfrac{39}{8}\nu + \tfrac{17}{24}\nu^2$ | $-2.112$ |
| The model, with the carried field fed back (below) | general relativity's | $-2.784$ |

The model was worked out here from the missing part's own energy, in three pieces. The total agrees term by term with
the published Hamiltonian of Wilson and Mathews' approximation. The difference vanishes for a light body round a heavy
one, as it must, because one body's space is exactly a rescaled flat space. For equal masses it is about a quarter of
the coefficient.

**The waves' timing.** Without the missing part the orbit at a given frequency is a little tighter, so the waves
carry energy away a little more slowly. Over a neutron-star binary's last minutes in a detector's band, from 10 Hz in
the waves to the innermost stable orbit, space built from the flow alone makes about 2.5 more orbits than general
relativity does. That is about 5 of the waves' cycles. Detectors follow the phase of such signals to well under one
cycle. So space from the flow alone would very likely be ruled out by the signals already seen, although that
estimate takes the waves' own source to be general relativity's and starts lower than the observed signals do. The
next section builds that source from the model.

**The field the model carries has the missing part.** The waves of the sections above are carried as a field, and
near the bodies that field is not only waves. Its source is the bodies' motion and the stress between their fields,
which is the same source as the missing part's. Solved for two bodies, the field near them matches general
relativity's missing part, worked out in closed form, to about 1 part in 10,000 at every point checked.

**Fed back.** So the field is now fed into the space the bodies move in, as model 5.3. The bodies feel the energy of
the field's part near them, worked out from the field's source for any positions and speeds. The pull reduces to a
known shape and three numbers, which the model finds by integrating over the field. They come out as the values that
turn Wilson and Mathews' approximation into general relativity, to 1 part in 10⁷. Two bodies were then moved step by
step with it:

| At the second order beyond Newton | General relativity | The flow alone | The flow with the field fed back |
| --- | --- | --- | --- |
| A circle's energy, $e_2$, for equal masses | $-2.784$ | $-2.112$ | $-2.784$ |
| The turning of an orbit of eccentricity 0.3, equal masses, its part at this order | 7.12706 | 6.80144 | 7.12706 |

The real test is the three numbers. They are found by integrating over the field, and they come out as the values
that general relativity needs. One of them, which a circle does not feel, comes out right too, so the feedback is
tested beyond step C's circles. Once the numbers are right, the bodies' motion follows: the turning of the orbit is
general relativity's to better than 1 part in 10⁹ of itself, which shows that the motion is computed correctly. The
column for the flow alone uses Wilson and Mathews' terms, taken from the literature, as the ones space without the
field's part gives. Solving for two bodies on a circle, below, confirms that it does.

**The flow at this order.** The flow's own terms at this order are not new rules. At the first order the model's
rules are Einstein's equations, written in the time kept by clocks falling with space and split by job:
- the ball law fixes how the flow spreads;
- the momentum constraint fixes how it swirls;
- the Hamiltonian constraint fixes space's scale.

At the second order they are the same equations, one order further, with the carried field as the part of space the
flow cannot make. For a body in a tide, general relativity's own metric meets these equations at that order. Worked
through there, they show two things that were not obvious:
- **The flow at this order is not built from products of the potentials, as at the first order.** It needs Poisson's
  equation, solved with the flow's own stress as its source.
- **It needs the carried field.** The field changes the rate of clocks, through the ball law, and so the flow. A
  quarter of the flow's correction near a body in a tide comes that way.

Without the carried field, the equations that remain cannot supply the field's part, so they should give Wilson and
Mathews' approximation.

**Two bodies on a circle, solved.** That was then checked by solving for two bodies on a circle directly. The quantity
compared is each body's clock: the time it keeps for each unit of the time in which the orbit turns, at a given
frequency. Unlike the energy, it needs no Hamiltonian, and it is what the model reads most directly.

The bodies were smeared into small balls, and every field was averaged over each ball. That is how the model moves a
body, with the space round it averaged. The balls were then shrunk towards points through several sizes. The orbit's
frequency came from the bodies' own averaged motion, and the energy was rebuilt from the clocks by the first law of
binary mechanics:

| Two equal masses, at the second order beyond Newton | Each body's clock, its term in $x^3$ | $e_2$ |
| --- | --- | --- |
| General relativity | $-1.04395$ | $-2.78385$ |
| The model, with the carried field, solved | $-1.04394$ | $-2.78382$ |
| Wilson and Mathews' approximation | $-0.79199$ | $-2.11198$ |
| The model with space from its flow alone, solved | $-0.79199$ | $-2.11198$ |

For masses of 1.4 and 0.35, both bodies' clocks match too, to 1 part in 10,000 or better. So without the carried field
the model's equations give Wilson and Mathews' approximation, as argued, and with it they give general relativity's.
The model's way of reading a body, as the space round it averaged, also gives at this order what general relativity's
own way of handling point bodies gives, for the clocks and for the motion.

The waves' own source at this order, which the field's energy and stress also enter, is the next section's subject.

??? derivation "The second order, in more detail"
    At the second order, general relativity's space near the bodies gains $4\hat W_{ij}/c^4$, where
    $\nabla^2\hat W_{ij} = -4\pi G\sigma_{ij} - \partial_iU\,\partial_jU$ for bodies at rest, $\sigma_{ij}$ being the
    bodies' momentum flux. The part of it that no change of coordinates or rescaling removes is measured by the
    Cotton–York tensor. In the model's slicing, for a body in another's tide, that tensor is 3.52 for this term (in
    units of the body's mass and the tide), and it is zero in a uniform field, as the equivalence principle requires.

    The carried field $\psi_{ij}$, with $h_{ij} = (4G/c^4)\psi_{ij}$, has the source $\sum mv_iv_j$ plus the cross
    stress $(\mathbf g_1\mathbf g_2 + \mathbf g_2\mathbf g_1 - \delta\,\mathbf g_1\cdot\mathbf g_2)/4\pi G$. Near the
    bodies it solves Poisson's equation, and $G\psi_{ij} = \hat W_{ij} - \tfrac12\delta_{ij}\hat W_{kk}$ exactly. The
    $\delta_{ij}$ term is a rescaling. The two-body cross term of $\hat W$ has a closed form,
    $-G^2m_1m_2(\partial_{1i}\partial_{2j} + \partial_{1j}\partial_{2i})\ln(r_1 + r_2 + r_{12})$, with the derivatives
    taken with respect to the bodies' positions. The field, solved mode by mode from smeared bodies and taken to point
    bodies, matches it to between $3\times10^{-5}$ and $1\times10^{-4}$.

    Without this part, the energy left out is the transverse-traceless (TT) part's. With its field equation solved and
    put back, it is

    $$
    H_{\rm TT} = -\frac{4\pi G}{c^4}\int\!\frac{d^3k}{(2\pi)^3}\,\frac{S^*\,\Pi\,S}{k^2}, \qquad
    S_{ij} = \sum mv_iv_j\,\delta + \frac{\partial_iU\,\partial_jU}{4\pi G},
    $$

    with $\Pi$ the TT projector. Each body's own stress drops out. On a circle,
    $-H_{\rm TT} = \mu c^2x^3\left(\tfrac54\nu + \tfrac38\nu^2\right)$: $\tfrac38\nu^2$ from the bodies' momentum fluxes
    against each other, $\tfrac34\nu$ from each against the stress, and $\tfrac12\nu$ from the stress against itself.
    At a given frequency the energy changes by $\delta H - \Omega\,d\delta H/d\Omega$, so $e_2$ gains
    $\tfrac52\nu + \tfrac34\nu^2$. Damour, Jaranowski and Schäfer (2000) give Wilson and Mathews' Hamiltonian at this
    order, and its difference from general relativity's is the same three terms. The orbit's separation at a given
    frequency changes by $\left(\tfrac38\nu^2 - \tfrac12\nu\right)x^2$, and the quadrupole's flux, which goes as $r^4$,
    by four times that. The orbit counts take the rate of the inspiral, $-F/(dE/dx)$, to the second order, with
    general relativity's flux there. Its coefficient, $-\tfrac{44711}{9072} + \tfrac{9271}{504}\nu + \tfrac{65}{18}\nu^2$,
    is the standard one. The next section builds it from the model's parts.

    Fed back (model 5.3), the TT field's energy is found for any positions and momenta. In the centre of mass, with
    $G = M = c = 1$, $p$ the first body's momentum over $\mu$ and $n$ along the separation, the bodies' momentum fluxes
    against each other give $-\tfrac{\nu^2}{8r}\left[3p^4 + 2p^2(n\cdot p)^2 + 3(n\cdot p)^4\right]$ from the TT kernel.
    The kernel against the cross stress is, by symmetry, $T_{ij} = (Gm_1m_2/r^2)(\alpha\,\delta_{ij} + \beta\,n_in_j)$,
    which gives $-8\pi\nu(\alpha p^2 + \beta(n\cdot p)^2)/r^2$, and the cross stress against itself gives
    $-4\pi c_0\nu/r^3$. Integrating over the field gives $32\pi\alpha = 3.0000$, $32\pi\beta = -9.0000$ and
    $8\pi c_0 = 1.0000$. With these, the flow's Hamiltonian (Wilson and Mathews') plus the field's equals general
    relativity's (ADM's) term by term, to $1.5\times10^{-7}$. The orbit's turning per radial period,
    $k = K - 1$, matches general relativity's formula $k = (3/j^2)\left[1 + \tfrac54(7 - 2\nu)/j^2 + \tfrac12(5 - 2\nu)E\right]$
    as $j$ grows, and the flow alone matches Wilson and Mathews' (Damour, Jaranowski and Schäfer, eq. 59).

??? derivation "The two bodies on a circle, solved"
    In time kept by clocks falling with space, the model's clock for a body moving at $\mathbf v$ is
    $(d\tau/dT)^2 = 1 - \gamma_{ij}w^iw^j/c^2$, with $\mathbf w = \mathbf v - \mathbf u$ its speed through the
    flow. Changing only the time, from harmonic time $t$ to $T = t + S/c$, shows that this equals general relativity's
    clock at every point, divided by the rate $dT/dt$. On a circle the rate is 1 along each body.

    Without the carried field, space loses $4\hat W^{\rm TT}_{ij}/c^4$, the TT part of $\hat W$, and the clocks'
    rate loses the part $\hat X^{\rm TT}$ that it makes. So at a body the flow alone's clock is ahead of general
    relativity's by $(2\hat W^{\rm TT}_{ij}v^iv^j + 4\hat X^{\rm TT})/c^6$. The bodies' momentum and force change
    with it. All three changes come from one term in the bodies' Lagrangian, $-4\pi G\,Q(S,S)/c^4$, the TT field's
    energy, with $Q(X,Y) = \int d^3k\,X^*\Pi Y/k^2$.

    Each body is a Gaussian ball of width $w$. Each field at the body is averaged over the ball, using the ball's own
    potential as the Green's function, which turns each average into one integral over space. This is done at eight
    widths, from 0.04 to 0.008 of the separation. What depends on a body alone is an exact power of $1/w$ and is
    dropped, and the rest is fitted as $c_{-2}/w^2 + c_{-1}/w + c_0 + c_1w + c_2w^2$. The part that stays, $c_0$, is
    compared with Hadamard's finite part for point bodies (Blanchet, Faye and Ponsot, 1998):

    - the potentials at the body, to 1 part in 10⁵;
    - the clock at $c^{-6}$, to 2 parts in 10⁵;
    - the body's momentum and force at $c^{-4}$, to 4 parts in 10⁴ of their values.

    No logarithm of $w$ appears.

    On a circle each body's momentum turns rigidly, so $F_x + \Omega P_y = 0$. At this order the centre of mass sits
    $0.288\gamma^2$ of the separation away from where Newton's split puts it, for masses of 1.4 and 0.35. So the two
    bodies' conditions are solved together. The clock and the motion were found at three speeds, so that their change
    with the speed is known, and the clock was re-expanded in $x = (GM\Omega/c^3)^{2/3}$.

    The first law of binary mechanics (Le Tiec, Blanchet and Whiting, 2012), $M - 2\Omega J = m_1z_1 + m_2z_2$, with
    $dE = \Omega\,dJ$, then gives $e_2$ from the clocks. The targets for both theories come from their Hamiltonians
    through the first law. For general relativity they also come from the regularized metric (Blanchet, Detweiler,
    Le Tiec and Whiting, 2010), and the two routes agree exactly. Run on the published values instead of the smeared
    ones, the same assembly gives the targets to rounding.

## The waves at the second order

The last section fed the carried field's part near the bodies into the space they move in. That made their motion
general relativity's at the second order beyond Newton. The waves the bodies send out have a source of their own, and
at this order that source changes too. Three things enter it that did not enter before:

- **The field's own energy and momentum.** The gravitational field between the bodies carries energy and momentum,
  and at this order they make waves alongside the bodies' own.
- **The carried field's part near the bodies.** This is the same part that was fed into the bodies' motion.
- **Finer detail in how the mass is arranged.** It shows in the waves at once, three times and four times the orbit's
  frequency.

General relativity's energy flux at this order is known exactly. For a circular orbit it adds a term in $x^2$ to the
flux of [The waves' next order](#the-waves-next-order). For two equal masses that term's number is $-0.104$. The term
splits into seven pieces, and each piece was built from a part of the model and compared with general relativity's:

| Piece of the term in $x^2$ | Equal masses | What gives it in the model |
| --- | --- | --- |
| The orbit's size, at the first order beyond Newton | $+8.403$ | the model's motion of two bodies (Part 4) |
| The main wave's source, at the first order | $+2.998$ | the bodies' source to that order, as in the main wave's correction above |
| The odd harmonics, from Newton's source | $0$ | the carried field (model 5.2) |
| The orbit's size, at the second order | $+1.417$ | the field's part near the bodies, fed into the motion (model 5.3) |
| The main wave's source, at the second order | $-13.068$ | the field's energy and the field's part near the bodies, worked out on a grid |
| The odd harmonics' sources, at the first order | $0$ | the bodies' energy and momentum and the field's momentum, worked out on a grid |
| The waves at four times the frequency, and the next detail at twice | $+0.146$ | the carried field (model 5.2), read far away |
| **All together** | $\mathbf{-0.104}$ | general relativity's is $-0.104$ |

The two pieces that are zero for equal masses are zero because the odd harmonics vanish then. They were checked at
two other mass ratios instead. Every piece matches general relativity's, to 2 parts in 10,000 or better.

**The main wave's source.** The largest piece, and the one where the model's new parts enter, is the source of the
wave at twice the orbit's frequency. It was worked out on a grid from the model's own fields. Each body was smeared
into a small ball, the carried field was solved from its own source, and the balls were then shrunk towards points.
Two pieces grow as the balls shrink. Each is a ball's own energy meeting a smooth field, and each was taken away
using its exact size. General relativity's two numbers for this source, for equal masses, are $-3.3564$ and
$3.1774$. The grid gives $-3.3570$ and $3.1774$. Of the piece's $-13.07$ in the table, $-8.83$ comes from the carried
field's part near the bodies.

**The field's momentum.** At the first order beyond Newton, the source of the odd harmonics includes the momentum of
the field between the bodies, built from the model's own flow and potential. For a mass ratio of 7 to 3 it changes
one of that source's numbers by about a tenth. With it, the numbers match general relativity's to 1 part in 100,000.

**The finest detail.** The waves at four times the orbit's frequency, and the finest part of those at twice, need
only Newton's source, delayed across the orbit. The carried field already carries them. Read far away and split into
patterns, their power comes out 1.4 parts in 10,000 below general relativity's.

**The near zone has to be in the waves.** It is natural to ask what happens if the field's part near the bodies is fed
into their motion but not into the waves' source. Then the term in $x^2$ is $+8.73$ for equal masses, not $-0.10$. A
binary of two 1.4 solar-mass neutron stars, followed from 10 Hz in the waves to the innermost stable orbit, makes
these numbers of orbits:

| From 10 Hz to the innermost stable orbit | Orbits |
| --- | --- |
| General relativity, to the second order | 8,151.2 |
| The model, with the field's part near the bodies in their motion and in the waves' source | 8,151.2 |
| The same part in the motion only | 8,141.9 |
| The same part in neither | 8,144.4 |

Left out of the waves' source, the near zone costs about 9 orbits, or about 18 of the waves' cycles. That is more than
the 2.5 orbits it costs when it is left out of the motion alone, and the two partly cancel when it is left out of
both. So a model that fed the field back into the bodies' motion but not into their waves would be further from the
signals that detectors see than one that used it nowhere. The model has to solve the carried field, take its part
near the bodies, and put it into the waves' source as well. That is what was done here.

At this order, as at the first, the model's parts are general relativity's in another form. The field's part near the
bodies is general relativity's missing part of space, and the model's potentials are general relativity's. So the
agreement shows that the model holds every piece of the flux, and shows which of its parts holds each one. It is not
a test where the model could have disagreed. The new finding is where the carried field has to go.

The flux was built one piece at a time, each at its own leading order, and not as one wave stepped forward in time on
the grid. A stepped wave would have to be read to about 1 part in a million to see the $x^2$ term.

??? derivation "The flux at the second order, piece by piece"
    General relativity's flux for a circle, to the second order, is
    $F = F_N\left[1 + f_1x + 4\pi x^{3/2} + f_2x^2\right]$ with
    $f_2 = -\tfrac{44711}{9072} + \tfrac{9271}{504}\nu + \tfrac{65}{18}\nu^2$ (Blanchet's review, eq. 483). It is built
    from the binary's moments: its mass moments $I_L$ and its current moments $J_L$, each an integral over a source
    density, with the orbit's frequency set by Kepler's law to the second order. Switching the pieces on one at a time
    splits $f_2$ into the seven pieces of the table, which add up to $f_2$ exactly for every $\nu$.

    The source densities follow from the field's own equation, $\tau^{\alpha\beta} = (c^4/16\pi G)\,\Box h^{\alpha\beta}$.
    At the first order the mass density's field part is a Laplacian, so the mass moments need only the bodies. The
    momentum density $\Sigma_i$ has the field part
    $(3/4\pi G)\,\partial_tV\,\partial_iV + (1/\pi G)\,\partial_kV(\partial_iV_k - \partial_kV_i)$
    already at the first order. That is the field's momentum in the table.

    On a circle the quadrupole's oscillating part goes as $\mu r^2(A - Bx)$, so the second-order quadrupole's share of
    $f_2$ is $2(A_2 - B_1)$. Its source has the field's energy, the carried field $\hat W$ near the bodies, and $\hat
    W$'s own source. For smeared bodies of width $w$ the grid's integrals have two terms in $1/w$, a body's
    self-energy met by its own motion's field and by the other body's potential, with exact coefficients
    $\sum_a\tfrac{16}{3}m_a^2v_a^2y_a^2/\sqrt\pi\,w$ and $-14\sum_a m_a^2m_by_a^2/\sqrt\pi\,w$. With them taken away, the
    rest is fitted to $w = 0$ through five widths. The delay across the orbit enters each moment with weights such as
    $r^2/14$, and the grid's own wave equation gives these weights to $10^{-9}$.

    The odd moments at the first order, $I_{ijk} = -\mu\Delta\left(D\,x^{\langle ijk\rangle} + F\,r^2v^{\langle
    ij}x^{k\rangle}/c^2\right)$ and $J_{ij} = -\mu\Delta\,H\,L^{\langle i}x^{j\rangle}$, give the piece
    $(1 - 4\nu)(8202d - 8201F + 168h)/3024$, where $d$ and $h$ are the coefficients of $Gm/rc^2$ in $D$ and $H$. The
    grid gives $d$, $F$ and $h$ to $10^{-5}$ or better at two mass ratios. The field's momentum adds
    $-1 + \tfrac72\nu$ to $h$.

    The orbit counts take the inspiral's rate, $-F/(dE/dx)$, to the second order with the tail, as in the earlier
    sections.

## The scorecard

| Question | Result |
| --- | --- |
| Can the model hold a wave passing through the plane? | ✅ It agrees with general relativity to about 10⁻⁵ of the wave's own effect |
| Can it hold a wave travelling across the plane? | ❌ With flat space, light is out by up to half of the effect. ✅ With curved space, it agrees to about 10⁻⁵ |
| Where do waves come from? | ✅ Space's own wave equation gives the quadrupole formula. The source, summed over all space, is right to 10⁻⁶ |
| Does a light body round a heavy one lose energy at the right rate? | ✅ Within 0.6% in energy and 1.3% in radius, which is the size of the first order beyond Newton |
| The Hulse–Taylor pulsar, with the reaction from Burke and Thorne's formula | ✅ 1.0000 ± 0.0001 of general relativity's rate. The motion and the reaction are both general relativity's own equations, so this tests the simulation |
| Do the waves, carried as a field, give the quadrupole formula? | ✅ To 1 part in 10,000 for wide orbits. Half of the wave comes from the stress in the field |
| Does the field's pull at the bodies take away what the waves carry off? | ✅ To 1 part in a million for the pulsar, and to 4 parts in 10,000 for an eccentricity of 0.6 |
| The Hulse–Taylor pulsar, with the reaction from the carried field | ✅ 1.00002 of general relativity's rate, with both bodies moving by the model's own motion |
| The waves' next order: the odd harmonics, the main wave's correction and the tail | ✅ Each matches general relativity's. The tail, which comes from the flowing space, is within 8 parts in 10,000 |
| How fast an inspiral speeds up, at the first order beyond Newton | ✅ $-2.903x$ with the carried waves, where general relativity gives $-2.899x$. With the formula's reaction it is $+1.497x$ |
| The orbits from 830 km apart to 210 km | ✅ 11,052.4 with the carried waves, where general relativity gives 11,048.4 to 11,050.3 |
| A circle's energy at the second order beyond Newton, with space from the flow alone (no feedback) | ❌ $e_2 = -2.112$ for equal masses, where general relativity gives $-2.784$. It is Wilson and Mathews' approximation, as the model's own two-body solve confirms |
| The same, in a neutron-star binary's timing | ❌ About 2.5 orbits too many from 10 Hz to the innermost stable orbit |
| Does the carried field hold the part of space that is missing? | ✅ Near the bodies it matches general relativity's, to about 1 part in 10,000 |
| The same at the second order, with the carried field fed back (model 5.3) | ✅ The field's pull, found by integrating over the field, is what general relativity needs, to 1 part in 10⁷. Then $e_2 = -2.784$, as general relativity's, and an orbit's turning matches general relativity's |
| Each body's clock on a circle at the second order, solved from bodies shrunk to points | ✅ General relativity's with the carried field, and Wilson and Mathews' without it, to 1 part in 10,000 or better, for equal masses and for 1.4 and 0.35. The energy rebuilt from the clocks gives $e_2 = -2.784$ and $-2.112$ |
| The energy the waves carry at the second order beyond Newton | ✅ Each of its seven pieces comes from the model's own parts and matches general relativity's, to 2 parts in 10,000 or better. For equal masses the term is $-0.104$, as general relativity's |
| The same, with the field's part near the bodies left out of the waves' source | ❌ The term is $+8.73$, and a neutron-star binary makes about 9 orbits too few from 10 Hz to the innermost stable orbit |

## What is left

- **The pull at the next order.** At the leading order the pull on the bodies is read from the field at the bodies.
  At the next order, the inspiral above takes energy from the orbit at the rate the waves carry it away, and the pull
  at the bodies at that order is not built. On a circular orbit the two give the same rate, but on an eccentric one
  they need not.
- **Eccentric orbits at the next order.** The next order's waves have been carried only for circular orbits.
- **The waves at the second order, as one wave.** The flux at that order is built from the model's parts one piece at
  a time, each at its own leading order, for circular orbits. It is not a single wave stepped forward on the grid, and
  the bodies are smeared balls taken to points, not points from the start.
- **The second order, for two bodies.** The solve for two bodies at the second order is for circular orbits. It
  finds the model's fields at each body by integrals over space, not by stepping the flow forward on a grid. One small
  piece, the stress between the two bodies' fields acting on itself, takes its value for point bodies rather than
  being computed for smeared ones. The bodies' motion in the simulations still uses Wilson and Mathews' Hamiltonian
  for the flow's own terms, which the solve confirms at this order.
- **The near zone from the grid.** The field's pull at the second order is worked out from the carried field's source,
  as its instantaneous part near the bodies. The field stepped on the grid carries only the parts that radiate.
- **Three dimensions.** The carried field is three-dimensional, but the simulation that moves particles works in a
  plane. So the players follow waves only along the binary's axis and in its plane.

*The code: engine/radiation.py, engine/wave_source.py, engine/wave_field.py and engine/metric.py (WaveSpacetime); the
studies binary_waves.py, grav_wave_curved.py, wave_source.py, flow_reaction.py and binary_inspiral.py. The carried
waves: wave_field.py (the waves far away, and half from the stress), wave_field_reaction.py (the pull at the bodies),
wave_field_eccentric.py (the balance on an ellipse, and the pulsar), wave_field_next.py (the odd harmonics),
wave_field_tail.py (the tail), wave_field_pn.py (the main wave's correction) and wave_field_chirp.py (the inspiral, and
the circular orbits' $k$ with the formula's reaction). The second order: second_order_space.py (the part of space
from the field's stress), second_order_field.py (the carried field against it), second_order_energy.py (a circle's
energy without it), second_order_phasing.py (the timing) and, fed back, engine/second_order.py and
second_order_feedback.py; the flow's rule, second_order_flow.py,
second_order_split.py and second_order_flow_rule.py. Two bodies on a circle, solved: second_order_redshift.py (the
clocks' targets), second_order_clock_bodies.py and second_order_clock_smeared.py (the clock without the field),
second_order_clock_whole.py (each body's whole clock), second_order_motion_smeared.py (the motion),
second_order_circle_smeared.py (the clocks on the circle, with the field) and second_order_alone_smeared.py (the
same without it). The waves at the second order: second_order_flux.py (general relativity's flux and its seven
pieces), second_order_source.py (the source densities), second_order_quadrupole.py and second_order_quadrupole_any.py
(the main wave's source at that order), second_order_quadrupole_model.py (that source split by the model's parts),
second_order_wave_grid.py (the same on a grid, from the model's fields), second_order_odd_moments.py (the odd
harmonics' sources and the finest detail) and second_order_timing.py (the flux and the orbit counts).*

!!! example "Going further"
    - [5.A Wave Flow in Flat Space](../rabbit-holes/wave-flow.md): why a wave across the plane needs curved space.
    - [References: gravitational waves](../references/references.md#gravitational-waves): the quadrupole formula, Peters and Mathews, and the Hulse–Taylor pulsar.
