# If Space Were Both

!!! wrong-turn "Wrong turn"
    Suppose space is one fluid that behaves as dark matter where it is dense and as dark energy where it is thin. Such fluids are known, and the best known is the Chaplygin gas. A universe made of it expands as ours does, and in a galaxy it is very nearly dust. But its pressure, which gives the push of dark energy, also stops clumps from growing. The only form that grows galaxies is the one whose two behaviours are so far apart that it is dark matter and dark energy side by side.

!!! abstract "Key points"
    - A fluid can keep its amount when it is squeezed, as dust does, and keep its density when it is spread, as dark energy does. The generalised Chaplygin gas does both, with one number, $\alpha$, saying how sharply it changes from one to the other. With $\alpha = 0$ it is dark matter and dark energy side by side.
    - The model's rule, that space flows at the escape speed from the mass inside, gives the right push or pull for a universe of any such fluid. The push comes from what the fluid keeps as it spreads. That is checked exactly, by algebra.
    - A universe of the original gas ($\alpha = 1$) expands much as ours does. The model's engine sends light through its flow and gets the reddening and the distance to a part in a million. Far supernovae fit it as well as they fit the standard account, once its share of dark energy is let free.
    - In the Milky Way's halo at the Sun the fluid is about 140,000 times as dense as it can be when thinnest, and with the original gas its pressure is 5 parts in 10¹¹ of its density. It is dust there, to that accuracy.
    - Even so, the pressure's push grows outward. With the original gas it equals the galaxy's pull 71,000 parsecs out. Even with $\alpha$ as small as 10⁻⁵ it does so 560,000 parsecs out, beyond the edge of the halo of [A Halo That Forms](forming-halo.md).
    - The same pressure stops clumps from growing. With the original gas a clump the size of a small galaxy grows to three ten-thousandths of the size it reaches in the standard account. Clumps of every size grow as they should only if $\alpha$ is below about 10⁻¹⁰, and with $\alpha$ below zero they grow without end. That is dark matter and dark energy side by side.
    - The model adds two problems of its own. A fluid with pressure does not fall freely with the flow, so it is matter moving through space and not space. And one fluid has one velocity at each place, while halos need streams of matter that pass through each other.
    - The fluid's thinnest density brings an acceleration of the size at which galaxies' halos start to count. It is the same coincidence of sizes that [If Space Piled Up](dense-space.md) found, in another form.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Reading a Flow](../explanatory-notes/reading-a-flow.md): what spreading means for a flow.
    - [Newton's Gravity](../explanatory-notes/newtonian-gravity.md): orbit speeds and the mass inside an orbit.
    - [General Relativity](../explanatory-notes/general-relativity.md): Einstein's equations, and what counts as a source of gravity.

## The question

Three pages took space to be a real fluid, and each fluid kept one thing as it was squeezed or spread.

| If space is a fluid that | What it keeps | Page |
| --- | --- | --- |
| cannot be squeezed | its volume | [If Space Could Not Be Squeezed](incompressible-space.md) |
| can be squeezed, and piles up as it falls in | its amount, which is its volume times its density | [If Space Piled Up](dense-space.md) |
| keeps the same density while its volume changes | its density | [If Space Were Dark Energy](dark-energy-space.md) |
| behaves as the second where it is dense and as the third where it is thin | its amount when squeezed, and its density when spread | this one |

The first was a dead end. The second built a halo with flat orbit speeds, as dark matter does. The third gave the
expanding universe and dark energy's push. Space in a galaxy is dense, and space between the galaxies is thin. So
could space be one fluid that does the second where it is dense and the third where it is thin? Then dark matter
and dark energy would be one thing.

## A fluid that does both

Follow a small piece of the fluid as it is squeezed or spread, and call its volume $V$. Dust keeps its amount, so
its density goes as $1/V$. Dark energy keeps its density. The simplest fluid that does the first when $V$ is small
and the second when $V$ is large is the Chaplygin gas
([Kamenshchik, Moschella and Pasquier, 2001](https://arxiv.org/abs/gr-qc/0103004)). Its generalised form
([Bento, Bertolami and Sen, 2002](https://arxiv.org/abs/gr-qc/0202064)) has a density $\rho$ that obeys

$$
\rho^{1+\alpha} = A + \frac{B}{V^{1+\alpha}}
$$

for two fixed numbers $A$ and $B$. When $V$ is small the second term wins, and $\rho V$ stays the same. When $V$
is large the first term wins, and $\rho$ settles at the fluid's thinnest density, $A^{1/(1+\alpha)}$. The number
$\alpha$ says how sharply the fluid changes from one to the other. With $\alpha = 1$ it is the original gas. With
$\alpha = 0$ the density is a fixed part plus a part that goes as $1/V$, which is dark energy and dark matter side
by side.

![A graph on scales of powers of ten. Across, the volume of a piece of the fluid; up, its density over the thinnest the fluid can be. A blue curve falls in a straight line from the top left, where it is marked as the Milky Way's halo at the Sun at about a hundred thousand, and bends near a volume of 1 to run flat at a density of 1. The bend is marked as the universe today. Grey dashed lines show dust alone, falling straight, and dark energy alone, flat](images/unifiedfluid.svg)

To behave this way the fluid must have a pressure, and the pressure must be negative: $p = -A c^2/\rho^\alpha$.
The work done by the pressure as the piece spreads is what keeps its density up. That is checked exactly, by
algebra. When the fluid is squeezed into half its volume, its density is multiplied by:

| Density at the start, over the thinnest | 1.001 | 1.1 | 2 | 10 | 1,000 |
| --- | --- | --- | --- | --- | --- |
| The original gas, $\alpha = 1$ | 1.003 | 1.23 | 1.80 | 1.992 | 2.000 |
| $\alpha = 0.1$ | 1.001 | 1.10 | 1.54 | 1.92 | 1.9995 |
| $\alpha = 0$, dark matter and dark energy | 1.001 | 1.09 | 1.50 | 1.90 | 1.999 |

Dust would double at any density, and dark energy would not change at all. The fluid is between the two, and
the denser it is, the more it behaves as dust.

## The universe made of it

[If Space Were Dark Energy](dark-energy-space.md) found that for space of one density everywhere, the model's rule
gives a flow in proportion to distance, $u = Hr$, with $H^2 = 8\pi G\rho/3$. That is Hubble's law and Friedmann's
equation. It also found that the flow slows if the density thins and pushes outward if it does not. The study
checks, by algebra, that this holds for any fluid of this kind. The flow's own acceleration is exactly the one
general relativity gives, $-\tfrac{4\pi G}{3}(\rho + 3p/c^2)\,r$, as long as the density changes as the fluid
keeps it. In the model the pressure never has to be put in. It enters only through what the fluid keeps as it
spreads.

So a universe made of the fluid is a universe the model can describe. Set it up as the standard account has ours
today: expanding at 67.4 km/s for each megaparsec, with dark energy 0.685 of its density. Here that means the
pressure today is 0.685 of $-\rho c^2$.

| $\alpha$ | Age, billion years | Starts to speed up, billion years | Speed of sound today |
| --- | --- | --- | --- |
| 0, the standard account | 13.80 | 7.70 | 0 |
| 0.2 | 13.26 | 8.05 | 0.37 $c$ |
| 0.5 | 12.68 | 8.40 | 0.59 $c$ |
| 1, the original gas | 12.04 | 8.75 | 0.83 $c$ |

Each universe slows at first, as one of dust would, and then speeds up, as one of dark energy does. The model's
engine sent light through the flow of the original gas, as [Light Across the Universe](dark-energy-light.md) did
for the standard account. The light's reddening came out within a part in a million of what the universe's growth
gives, and the distance it reached within a part in a million of the exact integral.

Against the 40 binned supernovae of the Pantheon sample, the standard account gives a sum of squared misses of 55
(about 39 would be a perfect fit). The original gas, with the same pressure today, gives 179. But the pressure
today is not known apart from the supernovae themselves. Let it be 0.830 of $-\rho c^2$ and the original gas gives
48, as good a fit as the standard account's best, which is 50. The supernovae cannot tell the two apart.

## Round a galaxy

Now take the fluid into the Milky Way. Its orbit speed at the Sun is 229 km/s, and a halo that keeps orbits at
that speed has a density $\rho = v^2/(4\pi G r^2)$. At the Sun that halo is about 140,000 times as dense as the
original gas is at its thinnest. Its pressure there is $-(\rho_\text{thinnest}/\rho)^{1+\alpha}$ times $\rho c^2$. For
the original gas that is 5 × 10⁻¹¹, so at the Sun the fluid is dust to that accuracy.

The pressure's strength is not what matters, though. What matters is how it changes from place to place, because a
pressure that falls outward pushes outward, as the air's pressure holds up the air. The halo thins outward, so its
pressure falls outward. Set against the galaxy's pull, its push grows with distance:

| $\alpha$ | Speed of sound at the Sun | The push is 1% of the pull at | The push equals the pull at |
| --- | --- | --- | --- |
| 10⁻⁵ | 2.3 km/s | 57,000 parsecs | 564,000 parsecs |
| 0.001 | 23 km/s | 6,000 parsecs | 57,000 parsecs |
| 0.1 | 128 km/s | about 1,000 parsecs | 10,000 parsecs |
| 1, the original gas | 2.1 km/s | 22,000 parsecs | 71,000 parsecs |

Where the push is as strong as the pull, the fluid is held up and cannot be the halo. The original gas fares
better than $\alpha = 0.1$ or 0.001, because its pressure falls off faster as it is squeezed, but even it is held
up 71,000 parsecs from the centre. With $\alpha = 10^{-5}$ the fluid is held up only beyond the edge of the halo that
[A Halo That Forms](forming-halo.md) grew, about 460,000 parsecs out.

The fluid would change from its dense behaviour to its thin one between the galaxies. A halo with a flat orbit
speed of 229 km/s would thin to the fluid's thinnest density about 3.3 million parsecs out. The Milky Way's
zero-gravity radius, where its pull and dark energy's push are equal, is 1.22 million parsecs, and inside it the
mean density is exactly twice dark energy's. In time, the change comes when the universe starts to speed up,
between 7.7 and 8.8 billion years after the Big Bang.

## Clumps

The test that decides it is how clumps grow. A clump of matter in the early universe pulls in more matter, and
grows. A fluid with pressure pushes back: in any clump smaller than the distance sound can cross while the clump
falls in, the pressure wins, and the clump swings to and fro as a sound wave instead of growing. The fluid's speed
of sound grows as the fluid thins, and today, for the original gas, it is 0.83 times the speed of light.

The study follows a small clump from when the universe was a thousandth of its size today. It measures each clump
today against the same clump in the standard account. Where a clump has been turned into a sound wave, it measures
the size of the wave's swing.

| $\alpha$ | A clump 1 Mpc across: a small galaxy, 2 × 10¹⁰ Suns of matter | 10 Mpc: a group of galaxies, 2 × 10¹³ Suns | 100 Mpc: 2 × 10¹⁶ Suns |
| --- | --- | --- | --- |
| 10⁻⁸ | 58% | 99% | 100% |
| 10⁻⁷ | 10% | 93% | 100% |
| 10⁻⁶ | 3% | 58% | 99% |
| 10⁻⁵ | 0.9% | 10% | 93% |
| 10⁻⁴ | 0.2% | 3% | 58% |
| 0.001 | 0.07% | 0.9% | 10% |
| 0.01 | 0.02% | 0.25% | 3% |
| 0.1 | 0.008% | 0.1% | 1.1% |
| 1, the original gas | 0.03% | 0.2% | 1.5% |

With the original gas, nothing the size of a galaxy or a group of galaxies forms at all. Its pressure holds up
every clump smaller than about 23 billion parsecs. The edge of the part of the universe we can see is 14 billion
parsecs away. The
table has a pattern: making $\alpha$ a hundred times smaller has the same effect as making the clump ten times
larger. So for a clump the size of a small galaxy to come within 1% of the standard account, $\alpha$ must be below
about 10⁻¹⁰. With $\alpha$ below zero the speed of sound is imaginary, and clumps grow without end instead: with
$\alpha = -10^{-4}$ a clump 10 Mpc across ends up 70 million times too large.

This is what [Sandvik, Tegmark, Zaldarriaga and Waga (2004)](https://arxiv.org/abs/astro-ph/0212114) found against
the measured pattern of galaxies on large scales: $\alpha$ must be within about 10⁻⁵ of zero. They put it as 99.999%
of the possible values ruled out, leaving only the standard account. Smaller clumps, as the table shows, need
$\alpha$ smaller still.

With $\alpha$ that small the fluid's two behaviours are as far apart as they can be. As soon as it is denser than
its thinnest density at all, it is dust, and the rest of it is a fixed density. That is dark matter and dark energy
side by side, with nothing to show that they are one fluid.

## Two problems that belong to the model

The test of clumps applies to any account of a fluid like this. In the model there are two more problems. They are
arguments, and no simulation tests them.

**A fluid with pressure does not fall freely.** In the model, space is what flows at the escape speed, and matter
falls freely through it. A pressure that changes from place to place pushes the fluid off that flow, as the
section on the galaxy found. So the fluid would not move with space. It would move through space, as matter does,
and it would then be a substance in space and not space itself.

**One fluid has one velocity at each place.** [If Space Piled Up](dense-space.md) found that a single stream of
space falling into a galaxy has to deliver about 4,000 solar masses a year to the centre. Where it is dense this
fluid is dust, so it meets the same problem. The way out found by [Streams That Cross](crossing-streams.md) is a
halo of streams that pass through each other, and a fluid cannot do that. Its pieces collide, and that is what
gives it a pressure. The two clusters of galaxies that collided in the Bullet Cluster show the dark matter of each
passing through the other, while their hot gas, which is a fluid, was held back
([Clowe and others, 2006](https://arxiv.org/abs/astro-ph/0608407)). [Bilić, Tupper and Viollier (2002)](https://arxiv.org/abs/astro-ph/0111325)
proposed that where the fluid has gathered into clumps it behaves as dark matter. But clumps that pass through each
other, as those in the Bullet Cluster did, would be matter in all but name.

## An acceleration of the right size

One thing in the fluid points somewhere. Its thinnest density, with the constant of gravity and the speed of light,
makes an acceleration, $c\sqrt{G\rho_\text{thinnest}}$. For dark energy's density that is 1.87 × 10⁻¹⁰ m/s², and
for the original gas set up as above it is 2.06 × 10⁻¹⁰. [If Space Piled Up](dense-space.md) found that every
galaxy's halo would have to start to count where the galaxy's own pull falls to 1.4 × 10⁻¹⁰ m/s². The two are
within 40% of each other.

This is not a new coincidence. Dark energy's density and its rate $H$ are tied by Friedmann's equation, so
$c\sqrt{G\rho}$ is $cH$ divided by about 2.9. It is the same match of sizes that [If Space Piled
Up](dense-space.md) found between $cH$ and the galaxies' acceleration. There are proposals in which dark matter
behaves as a fluid inside galaxies and so gives MOND's law there
([Berezhiani and Khoury, 2015](https://arxiv.org/abs/1507.01019)), and ones in which the galaxies' acceleration
comes from dark energy ([Verlinde, 2017](https://arxiv.org/abs/1611.02269)). But nothing in this fluid makes a halo
start where the pull falls to this acceleration.

## What to make of it

A fluid that is dark matter where it is dense and dark energy where it is thin can be written down, and the model
can describe a universe made of it. It passes the tests of the universe as a whole, and even the supernovae cannot
tell it apart from the standard account. It fails at the next test. The same pressure that gives the push of dark
energy stops clumps from growing, and to let galaxies form, the fluid has to change from one behaviour to the other
so sharply that it is two things in one name.

In the model it has two more problems. Its pressure would make it a substance moving through space rather than
space, and it can have only one stream at each place, where halos need many. So the combination does not rescue
[If Space Piled Up](dense-space.md). The answer to that page's problem is still the one in
[Streams That Cross](crossing-streams.md): cold dark matter, with dark energy beside it.

## What was not done

- **Clumps that have collapsed.** The study follows only small clumps. Once a clump has collapsed, the fluid
  inside it is dense and behaves as dust, and whether that could save the fluid was not looked at.
- **Ordinary matter.** The study's universe is made of the fluid alone. The atoms in it, and the radiation of the
  early universe, were left out. They would change the figures for the clumps a little and the conclusion not at
  all.
- **The sky's oldest light.** The pattern in the light left from the early universe tests the fluid too, and was
  not looked at.
- **Other fluids.** The Chaplygin gas is one family. The study did not try a fluid that changes from dust to dark
  energy at a density that is set some other way. Any such fluid has a pressure and a speed of sound, and the
  problem of the clumps comes with them.

!!! example "Going further"
    - [What Is Kept for Space](space-conservation.md): what is kept for space as it falls, if the flow is a fluid.
    - [References](../references/references.md#the-expanding-universe-dark-energy-and-dark-matter): the Chaplygin gas, the end of unified dark matter, and the Bullet Cluster.

*The code: studies/unified_fluid.py. The fluid's law, and the model's rule for a universe of any such fluid, are
checked exactly, by algebra. Light is followed by the engine's momentum step, each step 0.002 and 0.001 of the time
since the Big Bang. The integrals use Gauss and Legendre's rule, with 200 and 400 points, and agree to the
digits given. The clumps are stepped in the logarithm of the universe's size, 0.002 and 0.001 at a time, each step
exact for the equation's values at its middle. The step is checked on a universe of radiation, where the answer is
known exactly, to a part in 10⁸, and on the standard account against its growth integral, to a part in 10⁷. At half
the step the figures for the clumps change by up to 3% where pressure has cut a clump to a thousandth or less, and
by less than 0.1% for the rest. The equation for a clump is the one for a single fluid with pressure, from Mukhanov,
Feldman and Brandenberger (1992). The Milky Way's speed is Eilers and others' (studies/dark_energy_checks.py), and
the supernovae are the Pantheon sample (studies/universe_light.py).*
