# If Space Piled Up

!!! wrong-turn "Wrong turn"
    Suppose space is a real fluid that can be squeezed, so that it gets denser as it falls in, and suppose that density has weight. Every body then gathers a halo of space round it, and far out the halo gives orbits a flat speed, as dark matter does. It turns out to be cold dark matter by another name, and with a single stream of space it fails: the centre of the galaxy would have to swallow about four thousand solar masses a year.

!!! abstract "Key points"
    - If the amount of space is kept, its density round a star rises towards the star, as the distance to the power $-\tfrac32$. Without weight, that density changes nothing that can be measured.
    - With weight, the flow is still the model's rule, the escape speed from the mass inside, with the space's own mass counted. This is exact general relativity with a cloud of dust added to it, and is not a new theory.
    - A steady inflow round any body builds the same halo. Close in, orbits are Kepler's. Far out, the orbit speed is flat. The flat speed is not put in: every steady inflow ends that way.
    - For the Milky Way the density at the Sun comes out at 0.56 GeV/cm³, against 0.30 to 0.38 measured for dark matter. The inflow needed is about 4,000 solar masses a year, which in the age of the universe is 43 times the galaxy's whole mass.
    - Round the Sun, the planets allow an inflow of no more than 6 × 10⁻¹¹ solar masses a year. The Sun's halo would not reach its flat part within 134 parsecs, a hundred times the distance to the next star.
    - The way out is to let the streams of space pass through each other. That is what cold dark matter does, and the idea then says nothing that cold dark matter does not.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Reading a Flow](../explanatory-notes/reading-a-flow.md): what spreading means for a flow.
    - [Newton's Gravity](../explanatory-notes/newtonian-gravity.md): orbit speeds and the mass inside an orbit.
    - [General Relativity](../explanatory-notes/general-relativity.md): Einstein's equations, and what counts as a source of gravity.

## The question

[What Is Kept for Space](space-conservation.md) found that the model's flow loses volume everywhere round a body.
It also found the one way to make the books balance: give space a density that rises towards the body. With that
density, space behaves exactly like a thin cloud of dust falling from rest far away. The page left it there,
because nothing in the model fixes the density or needs it.

This page supposes that the density is real. It is the second of three pages on space as a real fluid.

| If space is a fluid that | What it keeps | Page |
| --- | --- | --- |
| cannot be squeezed | its volume | [If Space Could Not Be Squeezed](incompressible-space.md) |
| can be squeezed, and piles up as it falls in | its amount, which is its volume times its density | this one |
| keeps the same density while its volume changes | its density | [If Space Were Dark Energy](dark-energy-space.md) |

There are two questions. What does the density look like round a star and round a galaxy? And if the density has
weight, so that space pulls on things as matter does, how does it compare with dark matter?

## Round a star, if the density has no weight

Draw a sphere round the star. If the amount of space is kept, the same amount must cross a sphere of any size each
second. The amount crossing is the density times the speed times the sphere's area, so the density times
$u\,r^2$ is the same at every distance. The model's flow is $u = \sqrt{2GM/r}$, so the density goes as the distance
to the power $-\tfrac32$.

| Distance from the Sun | Density of space, as a multiple of its value at the Earth |
| --- | --- |
| The Sun's surface | 3,150 |
| Mercury | 4.2 |
| The Earth | 1 |
| Jupiter | 0.084 |
| Neptune | 0.0061 |
| 1,000 AU | 0.000032 |

Space is thin far out and thick near the star, and all of it ends in the star.

If the density has no weight, that is the whole story, and none of it can be measured. The flow is the model's
flow, things are carried by it as before, and the density is a number in a ledger. This is where
[What Is Kept for Space](space-conservation.md) stopped.

## Giving the density weight

Now suppose the density of space has weight, so that it pulls as matter of the same density would.

Einstein's equations say what the flow must then be. For a flow straight in, in flat space, one of them
([What Comes From Outside](../conclusion/from-outside.md) calls it the constraint) reads

$$
u^2 = \frac{2\,G\,M(r)}{r}
$$

where $M(r)$ is all the mass inside the distance $r$, with the mass of the space inside counted as well as the
star. This is the model's own rule, that space flows at the escape speed, with one change: the mass is the mass
inside.

The study checks the rest of Einstein's equations. With the flow given by that rule, with flat space, and with
the space's mass carried along by the flow, every one of them is satisfied exactly by a density with weight and
no pressure. That is a cloud of dust. The solution is a known one, Lemaître, Tolman and Bondi's for dust that
falls from rest far away, in the flowing form that [Lasky, Lun and Burston](https://arxiv.org/abs/gr-qc/0606003)
give it.

So this is not a new theory of gravity. It is general relativity with one more ingredient: a cold fluid without
pressure, which falls in with the flow because it is the flow.

## The steady halo

Take a body of mass $M_0$ and a steady inflow, in which a mass $\dot M$ of space crosses every sphere each second.
The two rules, the same amount through every sphere and the escape speed from the mass inside, can be solved
together, and the answer is short:

$$
M(r) = M_0\left[\,1 + \left(\frac{r}{r_t}\right)^{3/2}\right]^{2/3}
\qquad\text{with}\qquad
r_t = \left(\frac{M_0\sqrt{2GM_0}}{\dot M}\right)^{2/3}
$$

The distance $r_t$ is where the space's own mass starts to count. The study integrates the two rules outward
step by step and gets the same masses to nine digits.

| Distance, in units of $r_t$ | Mass inside, in units of $M_0$ | Orbit speed, in units of the flat speed | Density falls as the distance to the power |
| --- | --- | --- | --- |
| 0.1 | 1.02 | 3.20 | −1.52 |
| 1 | 1.59 | 1.26 | −1.75 |
| 10 | 10.2 | 1.010 | −1.99 |
| 100 | 100.1 | 1.0003 | −2.00 |

Close to the body the halo weighs little, orbits are Kepler's, and the density goes as the distance to the power
$-\tfrac32$, as in the table for the Sun above. Far out the mass inside grows in proportion to the distance, and
then four things hold.

- The orbit speed is the same at every distance: $v = \sqrt{GM_0/r_t}$.
- The flow is the same at every distance too, at $\sqrt2\,v$.
- The density is $v^2/4\pi G r^2$. This is the simplest halo that astronomers use for dark matter, the one called
  the isothermal sphere.
- The inflow and the flat speed fix each other: $\dot M = \sqrt2\,v^3/G$.

A flat orbit speed is what is measured in the outer parts of galaxies, and it is the first evidence for dark
matter. Here it is not put in. Any steady inflow, large or small, ends in a halo with a flat orbit speed.

The halo is not quite steady. The body at the centre gains the mass $\dot M$ every second, so the picture holds
only for as long as the mass that has arrived is small beside the body's own.

## Round the Milky Way

The Sun goes round the centre of the Milky Way at 229 km/s
([Eilers and others, 2019](https://arxiv.org/abs/1810.09466)), and the orbit speed stays close to that far beyond
the Sun. Suppose a halo of space makes it so.

| | Space that piles up | Measured |
| --- | --- | --- |
| Density at the Sun | 0.56 GeV/cm³ | dark matter: 0.30 (Eilers and others) to 0.38 ([McMillan, 2017](https://arxiv.org/abs/1608.00971)) |
| Where the halo starts to count, $r_t$, for the mass of the galaxy's stars | 4.5 kiloparsecs | the Sun is 8.1 kiloparsecs out |
| Speed of the halo at the Sun | 324 km/s, all of it towards the centre | |
| Mass flowing in | 4,040 solar masses a year | |

(A GeV/cm³ is the unit dark matter is usually quoted in, and is about the mass of one hydrogen atom in each cubic
centimetre.) The density is the right size. It comes out high because the whole of the orbit speed has been given
to the halo, and the stars supply part of it.

The trouble is the last row. A steady halo is a steady inflow, and the mass has to arrive somewhere.

| | Solar masses |
| --- | --- |
| Mass arriving at the centre in the age of the universe, 13.8 billion years | 5.6 × 10¹³ |
| The Milky Way's whole mass, dark matter included (McMillan) | 1.3 × 10¹² |
| The black hole at the centre ([GRAVITY Collaboration, 2022](https://arxiv.org/abs/2112.07478)) | 4.3 × 10⁶ |

The inflow would deliver 43 times the galaxy's whole mass. The black hole at the centre weighs about as much as
a thousand years of it.

There are three ways out, and each gives something up.

1. **The mass vanishes at the centre.** Then the amount of space is not kept after all, which was the starting
   point of the page.
2. **The halo is young.** The inflow delivers the mass of the central black hole in about a thousand years, so a
   steady halo could not be much older than that. The galaxy's stars have kept their orbits for billions of years.
3. **The streams pass through each other.** Space falling in from one side meets space falling in from the other
   at the centre. If the two streams pass through each other, each goes on out the far side, slows, and falls back.
   Nothing collects at the centre, and the halo is made of many streams, in and out, that on average stand still.

The third is how cold dark matter is understood to work. Its particles fall in, pass through the middle and come
out again, and the halo they build is close to this one: for a halo that grows by steady infall the density falls
as the distance to the power $-\tfrac94$ ([Fillmore and Goldreich, 1984](https://ui.adsabs.harvard.edu/abs/1984ApJ...281....1F);
[Bertschinger, 1985](https://ui.adsabs.harvard.edu/abs/1985ApJS...58...39B)). On this site, streams of space that
pass through each other are the subject of [Two Flows at Once](superposition.md), and
[Where This Has Been Seen Before](waves-seen-before.md) notes that cosmologists treat streams of dark matter the
same way. With the third way out, space that piles up is cold dark matter in everything but its name.

## Round the Sun

Nothing fixes how much space a body draws in, so the Sun's halo has to be found by looking. The motions of the
planets would show any extra mass spread through the Solar System, and they show none: there is no more than
1.1 × 10⁻¹⁷ kg/m³ at Saturn's orbit ([Pitjev and Pitjeva, 2013](https://arxiv.org/abs/1306.5534)).

| For the Sun, the planets allow | |
| --- | --- |
| Mass flowing in | no more than 6.1 × 10⁻¹¹ solar masses a year |
| Mass of space inside Saturn's orbit | no more than 1.4 × 10⁻¹⁰ solar masses |
| Where the halo starts to count, $r_t$ | no nearer than 134 parsecs |
| The halo's flat orbit speed | no more than 5.7 m/s |

The nearest star is 1.3 parsecs away, so the Sun's halo never reaches its flat part. Long before it does, the
Sun's flow has given way to the galaxy's.

The limit is a real constraint on the idea all the same. If each star drew in space in proportion to its mass, at
the rate the Milky Way as a whole would need, the Sun's inflow would be 1,200 times what the planets allow. So
the galaxy's halo could not be the sum of its stars' halos. It would have to belong to the galaxy as a whole.

## How it compares with dark matter

| | Dark matter as it is usually understood | Space that piles up |
| --- | --- | --- |
| What it is | particles that have not yet been found | the density of space itself |
| The equations it obeys | general relativity, with a cold fluid that has no pressure | the same |
| How it moves | on orbits in every direction, so a halo stands still on average | inward only, at $\sqrt2$ times the orbit speed |
| Density near a single star | hardly changed by the star | as the distance to the power $-\tfrac32$ |
| Density in a galaxy's halo | falls as the distance near the centre and as its cube far out (Navarro, Frenk and White's profile) | falls as the square of the distance, without end |
| Flat orbit speeds | each galaxy's halo is fitted to them | every steady inflow gives one |
| Mass arriving at the centre | none | 4,000 solar masses a year for the Milky Way |

Two things are in its favour. The flat orbit speed comes for nothing, and no new kind of particle is needed.
Against it, the halo never ends, so its mass has no limit. The size of the inflow is free, where measurement finds
a tight rule between a galaxy's flat speed and the mass of its stars and gas. And the mass has to go somewhere.

## What to make of it

**It is the dust that the model's space already resembles.** [What Is Kept for Space](space-conservation.md)
found that a followed piece of space behaves as a cloud of falling dust. Giving space a density with weight turns
the resemblance into the thing itself, and general relativity already knows what that thing does.

**As a single stream it fails.** A halo made of space falling steadily in gives the right density at the Sun and
a flat orbit speed, and then delivers the mass of dozens of galaxies to a point where a few million solar masses
sit.

**With many streams it is cold dark matter.** Letting the streams cross removes the problem and the difference
together. What is left is a suggestion about what dark matter is made of, which this site has no way to test.

Another proposal on flowing space also takes on dark matter.
[Cahill's](../references/prior-work.md#other-flowing-space-proposals) adds a new term with a new constant to the
flow's own equation. The idea on this page adds nothing to the equations, which is why it ends where general
relativity with cold dark matter does.

## What was not done

- **No run to watch.** The halo was worked out by the study's own short calculation, and nothing was run in the
  simulator.
- **A halo that changes with time.** Only the steady halo was solved. The halo of a body that is growing, and the
  way a halo first forms, were not.
- **A galaxy with its stars spread out.** The body here is a single point. A real galaxy's stars reach past the
  distance where the halo starts to count.
- **Streams that cross.** The third way out was described and not worked out.
- **A supply from dark energy.** The halo needs space to arrive from outside. [Dark Energy Round a
  Galaxy](dark-energy-galaxies.md) tries the space that is made where a galaxy's inward flow meets the universe's
  outward flow, and finds a twentieth of what is needed.
- **The other evidence for dark matter.** Colliding clusters of galaxies, the bending of light by clusters, and
  the pattern in the sky's oldest light were not looked at.

!!! example "Going further"
    - [What Is Kept for Space](space-conservation.md): the density that makes the amount of space balance.
    - [Where This Has Been Seen Before](waves-seen-before.md): streams of dark matter that cross, in cosmology.
    - [Prior Work](../references/prior-work.md): other proposals that describe gravity as flowing space.

*The code: studies/space_as_substance.py, part B. Einstein's equations are checked exactly, by algebra. The steady
halo is integrated outward with a fourth-order Runge–Kutta step, 400 and 800 steps from a thousandth of $r_t$ to
each distance in the table.*
