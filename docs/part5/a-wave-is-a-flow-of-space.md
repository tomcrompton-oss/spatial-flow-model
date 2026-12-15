# A Wave Is a Flow of Space

!!! abstract "Key points"
    - A gravitational wave passing through the plane is a flow of flat space, and a ring of free particles moves with it.
    - A wave travelling across the plane also curves space. As a flow of flat space, model 5.A, it sends light the wrong way by up to half of the wave's effect.
    - With space curved by how the flow varies along the wave, as Part 2 curved it, both waves are held to about 1 part in 100,000.

## Where we are

[Part 4](../part4/conclusion.md) ended with bodies that move each other as general relativity's do, to the first order
beyond Newton. Before asking how such bodies send out waves, this page asks something simpler: can the model's space
hold a gravitational wave at all?

## A wave passing through the plane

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

<iframe src="../../viewer/index.html?player&run=../runs/gravWave/gravWave.full.json" width="100%" height="560" loading="lazy" title="Rings of free particles in a wave through the plane"></iframe>

*Three rings of free particles in a 100 Hz wave passing through the plane, exaggerated to $h = 0.2$: plus polarization
(left), cross (middle) and circular (right). Each moves with its space.*
[Open full screen](../../viewer/index.html?run=../runs/gravWave/gravWave.full.json){ target=_blank }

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

The player below shows the difference. A wave travels from left to right across the plane, exaggerated to a strain
of 0.1. Rows of free particles move along with it at half the speed of light. General relativity says each particle
keeps its place across the wave, apart from the wave's own small stretch. With space curved (blue), the particles do
that, to within 0.6% of their distance from the middle line, which is the size of the terms this large strain adds.
In flat space (red, dotted), they wander off by up to a third of that distance.

<iframe src="../../viewer/index.html?player&run=../runs/waveAcrossPlayer/waveAcrossPlayer.full.json" width="100%" height="560" loading="lazy" title="Fast particles in a wave across the plane, with flat space and with curved space"></iframe>

*Press Play: a 100 Hz wave travelling from left to right, with its strain exaggerated to 0.1, and free particles
moving along it at half the speed of light, 300 to 900 km either side of its middle line. Blue: the model with space
curved. Red, dotted: model 5.A, the same flow in flat space. The results are the same when the step is halved.*
[Open full screen](../../viewer/index.html?run=../runs/waveAcrossPlayer/waveAcrossPlayer.full.json){ target=_blank }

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


## What this page found

A wave is a flow of space. Through the plane, a flow of flat space is enough. Across the plane, the flow also curves
space, and the model's space, curved as Part 2 curved it, holds that too. The next page asks where such waves come from.

*The code: engine/waves.py and engine/metric.py (WaveSpacetime). The studies: grav_wave.py (the wave through the plane,
and the player) and grav_wave_curved.py (the wave across the plane, flat and curved) and wave_across_player.py (the
player of the wave across the plane).*

!!! example "Going further"
    - [5.A Wave Flow in Flat Space](../rabbit-holes/wave-flow.md): why a wave across the plane needs curved space.
