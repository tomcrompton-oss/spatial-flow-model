# 5.A Wave Flow in Flat Space

!!! wrong-turn "Wrong turn"
    A gravitational wave written as a flow of flat space. It is exactly right for a wave travelling straight through the plane, and out by up to half the wave's effect for light crossing at an angle. Curving space, as model 2.2 does, puts it right.

*A model that was not kept, for one kind of wave. It is introduced in [Part 5](../part5/a-wave-is-a-flow-of-space.md).*

## The idea

A gravitational wave stretches space one way while squeezing it the other. A stretch that changes with time is a
flow: the space on one side is moving away from the space on the other. So write the wave as a flow of flat space,
with no curving of space at all. For a wave of strain $h$ the flow is

$$
\mathbf u = \tfrac12\,\dot h\,(\mathbf m\cdot\mathbf X)\,\mathbf m
$$

with $\mathbf m$ the direction the wave stretches along and $\dot h$ how fast the strain is changing.

## Why it was worth trying

For a wave travelling straight through the plane of the simulation it is exactly right. General relativity's own
description of that wave, with distances measured properly, is flat space flowing in just this way. Free particles
stay with the space, and a ring of them stretches and squeezes as the space does. Against general relativity, free
particles, particles started at rest, and light sent to a mirror and back all agree to about $10^{-5}$ of the wave's
own effect.

It is also the simplest picture. Part 1's whole model is flat space flowing.

## Why it fails

It fails for a wave travelling *across* the plane, from left to right. Written out, general relativity's form for
that wave has three parts. Two of them are the flow above. The third is not a flow. It curves space, by an amount set
by how fast the flow changes along the wave, and flat space cannot hold it.

| At $h = 10^{-6}$, against general relativity | Wave flow in flat space (5.A) | The same flow with space curved |
| --- | --- | --- |
| Light to a mirror and back, at any angle, over 0.01 to 1 wavelength (error / $hL/c$) | 0.46 | $9 \times 10^{-6}$ |
| Particles moving along the wave at up to 0.99c (error / $h y_0$) | 2.9 | $1.2 \times 10^{-6}$ |

Slow things come out right in flat space. Light at an angle to the wave is out by up to half of the wave's whole
effect, and a particle moving fast along the wave misses its place by about three times the strain. A detector that
times light along its arms, which is what a real gravitational-wave detector does, would read the wrong signal for a
wave arriving that way.

## What replaced it

The same flow, with space curved. By Part 5 the model already curves space: [Curved Space](../part2/curved-space.md),
model 2.2, set its shape round bodies. The wave's third part is simply space's shape,

$$
\gamma = \delta + a\,(\mathbf n\mathbf m + \mathbf m\mathbf n) + a^2\,\mathbf n\mathbf n, \qquad a = \frac{\dot h\,(\mathbf m\cdot\mathbf X)}{2c}
$$

with $\mathbf n$ the direction the wave travels in. With it the wave across the plane is held as exactly as the wave
through it. The wave is still a flow of space, and space is curved by how that flow varies along the wave.

*The code: studies/grav_wave.py (the wave through the plane), studies/grav_wave_across.py and
studies/grav_wave_curved.py (the wave across it, flat and curved); the flow:
`SpecialFlowCalculator([], 2, wave=PlaneWave(...))`; with space curved: `MetricCalculator(WaveSpacetime(wave, 'flow'))`.*
