# Part 7 – The Expanding Universe

!!! abstract "Key points"
    - Model 7.1 keeps Part 1's rule as it is and adds one thing: space has a small density, with weight, that stays the same as space spreads.
    - For space of one density everywhere, the rule that space flows at the escape speed from the mass inside gives a flow in proportion to distance. That is Hubble's law, and the rate is Friedmann's equation.
    - If the density thins as space spreads, as matter's does, the flow slows. If it stays the same, the flow is steady, and a steady flow of this kind pushes outward. Dark energy's push needs no pressure to be put in.
    - The density is put in by hand, at its measured value. The model does not say why space has it.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Reading a Flow](../explanatory-notes/reading-a-flow.md): what spreading means for a flow.
    - [General Relativity](../explanatory-notes/general-relativity.md): Einstein's equations, and what counts as a source of gravity.
    - [Gullstrand–Painlevé Coordinates](../explanatory-notes/gullstrand-painleve.md): the flowing form of a spacetime.

## Where we are

Parts 1 to 6 dealt with bodies: one, then several, at rest and then moving, with the waves they send out and the
horizons they can have. Far from every body, space was at rest. That is not the universe we live in. The galaxies
are moving apart, and since 1998 it has been known that they are moving apart faster and faster. Whatever is
making the expansion speed up is called dark energy. [Origins and Objectives](../about/why.md) named it as one of
the things that a different view of general relativity might help with.

This Part asks what the model's one rule says about it.

## Space that keeps its density

Follow a small piece of space as it flows in towards a body. It shrinks all the way down, and nothing piles up in
its place. More space flows into any fixed region than flows out
([What Is Kept for Space](../rabbit-holes/space-conservation.md)). So the model's space behaves like a fluid whose
density stays the same while its volume changes. Squeeze it into half the volume and half of it has gone. Let it
spread into twice the volume and there is twice as much of it. Its density, so far, has been nothing.

That is not like any fluid on a kitchen table, but it is how dark energy behaves. As the universe grows, the
density of dark energy does not thin out. New space arrives with the same density as the old.

**Model 7.1** gives the model's space a small density, with weight, that stays the same as space spreads and
shrinks. Nothing else changes. Space still flows at the escape speed, and things still move through it by the
rules of Part 1.

## A universe of nothing but space

Start with no bodies at all, only space of the same density $\rho$ everywhere.

Space flows at the escape speed from the mass inside, $u^2 = 2GM(r)/r$. The mass inside a sphere of radius $r$ is
the density times the sphere's volume, so

$$
u = H\,r
\qquad\text{with}\qquad
H^2 = \frac{8\pi G\rho}{3}
$$

The flow is in proportion to the distance. That is Hubble's law, and the second equation is Friedmann's, the
equation that cosmology uses for the rate of expansion. Both come from the model's one rule. The rule gives the
flow's speed and not its direction. It allows a universe that falls together as well as one that flies apart, and
the sky shows that ours flies apart. Any point can be taken as the centre, because a flow in proportion to distance
looks the same from every point that moves with it.

What happens next depends on what fills the space.

| | Matter | Dark energy |
| --- | --- | --- |
| As space spreads, its density | thins | stays the same |
| So the rate $H$ | falls: each second it changes by $-\tfrac32H^2$ | stays the same |
| The flow is | not steady | steady |
| A thing carried by the flow speeds up at | $-\tfrac12H^2r$, towards the centre | $+H^2r$, away from the centre |

??? derivation "Working out the last two rows"
    A sphere carried by the flow keeps the same matter inside it, so its density falls as its volume grows. The
    sphere's radius grows at $Hr$, so its volume grows at $3H$ times itself each second, and

    $$
    \frac{d\rho}{dt} = -3H\rho
    $$

    Friedmann's equation, $H^2 = 8\pi G\rho/3$, then gives

    $$
    2H\frac{dH}{dt} = \frac{8\pi G}{3}\frac{d\rho}{dt} = -3H\cdot\frac{8\pi G\rho}{3} = -3H^3,
    \qquad
    \frac{dH}{dt} = -\tfrac32H^2
    $$

    For dark energy the density stays the same, so $H$ does too. A thing carried by the flow moves at $Hr$, and as
    it goes both $H$ and $r$ change, so it speeds up at

    $$
    \frac{d}{dt}\left(Hr\right) = \frac{dH}{dt}\,r + H\,\frac{dr}{dt} = \left(\frac{dH}{dt} + H^2\right)r
    $$

    That is $-\tfrac12H^2r$ for matter and $+H^2r$ for dark energy. Newton's pull at the edge of a sphere of matter
    is $GM/r^2 = \tfrac{4\pi}{3}G\rho\,r = \tfrac12H^2r$, towards the centre, which is the first. The second is
    twice that size, away from the centre.

The study checks both columns against Einstein's equations, exactly. The first is the universe of matter alone,
which slows as it expands. The second is the universe of dark energy alone, which is de Sitter's, in the flowing
form that [Parikh](https://arxiv.org/abs/hep-th/0204107) gives it. It is the only universe of one density whose
flow is steady.

## Why it pushes

The last row of the table is the surprising one. The two spheres hold the same mass. The matter pulls inward, as
Newton's law says it should. The dark energy pushes outward, twice as hard.

In the model a thing at rest in space speeds up as the space round it does. In a steady flow outward, each piece
of space moves to where the flow is faster, so it speeds up, away from the centre. That is all the push is.

General relativity's usual account is different in words. There the pressure of a fluid counts as a source of
gravity alongside its density, and dark energy has a pressure that is negative and as large as its density, which
turns the pull into a push of twice the size. The flow picture needs no pressure put in. The push follows from the
density staying the same, because that is what makes the flow steady. The two accounts are the same solution of
the same equations.

## The measured figures

The density is put in at the value that is measured, and it is small ([Planck Collaboration, 2018](https://arxiv.org/abs/1807.06209): the universe
expands at 67.4 km/s for each million parsecs of distance, and dark energy is 68.5% of its density).

| For dark energy alone | |
| --- | --- |
| Its density | 5.9 × 10⁻²⁷ kg/m³, about three and a half hydrogen atoms in each cubic metre |
| The rate $H$ | 1.8 × 10⁻¹⁸ each second |
| Each volume of space grows by | 17% in a billion years |
| The flow reaches the speed of light at | 17.5 billion light years |

## A horizon round us

Beyond 17.5 billion light years space flows away from us faster than light, and light sent towards us from there
is carried off. It is a horizon made the same way as a black hole's, by a flow that reaches the speed of light
([Black Holes](../part1/black-holes.md)). The difference is that this one surrounds us, and the space beyond it
flows outward.

The next two pages take this further. [Round a Star](round-a-star.md) puts a body into the flow, and finds that the
universe's horizon glows as a black hole's does. [Light Across the Universe](light.md) adds matter, sends light
through the flow, and sets it against the supernovae from which dark energy was found.

!!! example "Going further"
    - [What Is Kept for Space](../rabbit-holes/space-conservation.md): the loss of volume that makes the model's space keep its density.
    - [If Space Piled Up](../rabbit-holes/dense-space.md): what happens if space is a fluid that does pile up as it falls in.

*The code: studies/space_as_substance.py, part C, for the two universes and their checks against Einstein's
equations.*
