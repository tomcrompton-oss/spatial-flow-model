# Light Across the Universe

!!! open-passage "Open passage"
    The flow of an expanding universe was found on the page before this one, and no light was sent through it. This page sends it. The model's simulator gives the reddening of far light and the faintness of far supernovae, which is the measurement from which dark energy was found. It also shows how light reaches us from places where space has always flowed away faster than light.

!!! abstract "Key points"
    - Light crossing the universe's flow is reddened by exactly the amount the universe has grown since the light set out. In the flow picture, each stretch of spreading space that the light crosses takes a share off its momentum.
    - A far source looks fainter with dark energy than without it: 30% fainter for light reddened by a half. The 40 binned supernovae of the Pantheon sample are fitted by matter and dark energy together, and are missed by matter alone by five times as much.
    - Every source whose light is reddened by more than 1.59 was in space that flowed away from us faster than light when it sent that light. The light was carried away at first and arrived all the same, because the flow at any one distance slows as the universe ages.
    - Light sent today will reach us only from within 16.7 billion light years. Light has already reached us from places that are now 47 billion light years away.
    - All of this is the standard account of the universe. Nothing in it is new, and the density of dark energy is still put in by hand.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Reading a Flow](../explanatory-notes/reading-a-flow.md): what spreading means for a flow.
    - [Gullstrand–Painlevé Coordinates](../explanatory-notes/gullstrand-painleve.md): the flowing form of a spacetime.

## The question

[If Space Were Dark Energy](dark-energy-space.md) found that the model's one rule, that space flows at the escape
speed from the mass inside, gives the expanding universe. For evenly spread matter with dark energy, in flat space,
the flow away from any chosen place is

$$
u = H(t)\,x
\qquad\text{with}\qquad
H(t) = H_\Lambda\,\coth\left(\tfrac32 H_\Lambda t\right)
$$

where $H_\Lambda$ is the rate that dark energy alone would give, 1.8 × 10⁻¹⁸ each second. That page checked the
flow against Einstein's equations by algebra. It did not send anything through the flow, and so it never reached
the evidence for dark energy, which is a measurement of light.

Dark energy was found in 1998, by two groups who measured how bright far supernovae look
([Riess and others](https://arxiv.org/abs/astro-ph/9805201);
[Perlmutter and others](https://arxiv.org/abs/astro-ph/9812133)). The supernovae were fainter than a universe of
matter alone allows. This page repeats that test with the model's simulator.

This flow is also the first on the site's dark energy pages that changes with time. The flow round a star in dark
energy is steady. This one is fast at first and slows, and it never becomes steady until the matter has thinned
away.

## Why far light is red

Light is sent outward from one place at one moment, and the simulator follows it until today, 13.8 billion years
after the Big Bang. Observers who move with the flow measure the light's momentum as it passes. The reddening,
which astronomers write as $z$, is how far that momentum has fallen: a reddening of 1 means the light arrives with
half the momentum it set out with, and twice the wavelength.

| The light was sent at | when the universe was this share of its size today | The simulator's reddening | The distance it has reached today |
| --- | --- | --- | --- |
| 12.45 billion years | 1/1.1 | 0.1000000 | 1.416 billion light years |
| 8.59 billion years | 1/1.5 | 0.4999998 | 6.365 billion light years |
| 5.85 billion years | 1/2 | 0.9999996 | 11.093 billion light years |
| 3.27 billion years | 1/3 | 1.9999990 | 17.326 billion light years |
| 1.17 billion years | 1/6 | 4.9999966 | 25.916 billion light years |
| 0.47 billion years | 1/11 | 9.9999916 | 31.421 billion light years |

The reddening is the growth of the universe since the light was sent, less 1. The simulator gives it to better
than a part in a million, and the distances agree with the exact sum to a part in ten million.

The standard account says that the light's wavelength is stretched with the space it crosses. The flow picture says
the same thing in its own words. The space in front of the light is flowing away a little faster than the space
behind it, because the flow grows with distance. Crossing each stretch, the light loses a share of its momentum
equal to that difference in speed over the speed of light. Added up along the way, the losses come to

$$
\frac{dp}{dt} = -H\,p
$$

which is the same rate at which the universe grows. This is the rule the simulator uses for every path on the
site: a thing moving through flowing space has its momentum changed by the difference in the flow between where it
was and where it is. Nothing was added for the universe.

## How bright a far source looks

The light from a source spreads over a sphere. By the time it reaches us, the radius of that sphere is the distance
in the last column of the table. The light is then dimmed twice more by the reddening. Each piece of light carries
less, and the pieces arrive less often. So a source whose light is reddened by $z$ looks as faint as it would if it
were $(1+z)$ times as far away as the light has reached.

How far the light has reached depends on how fast the universe was growing while the light was on its way. That is
where dark energy shows. Take two universes that expand at the same rate today, 67.4 km/s for each million parsecs.
One has dark energy as 68.5% of its density, as measured. The other has matter alone.

| Light reddened by | Looks this far away, with dark energy | With matter alone | With dark energy the source is |
| --- | --- | --- | --- |
| 0.1 | 1.56 billion light years | 1.49 billion light years | 9% fainter |
| 0.5 | 9.55 billion light years | 7.99 billion light years | 30% fainter |
| 1.0 | 22.19 billion light years | 17.00 billion light years | 41% fainter |
| 1.5 | 36.55 billion light years | 26.66 billion light years | 47% fainter |

A universe of matter alone has been slowing all its life, so it was growing faster in the past, and less time has
gone by since any given reddening. Its light has had less far to come. With dark energy the universe has been
speeding up for the last 6 billion years, the light has been longer on its way, and the source looks fainter.

The ages differ in the same way. The universe with dark energy is 13.8 billion years old. The one with matter alone
would be 9.7 billion years old, which is younger than its oldest stars.

## The supernovae

A supernova of the kind called Type Ia reaches very nearly the same brightness every time, so how bright one looks
tells how far away it is. The Pantheon sample ([Scolnic and others, 2018](https://arxiv.org/abs/1710.00845)) gathers
1,048 of them and gives their brightnesses in 40 bins, from a reddening of 0.014 to 1.61.

The study sets each account against those 40 bins. One number is left free for each account, because the true
brightness of a supernova is not known apart from the rate of expansion. The score is the sum of the squares of the
misses, each measured in units of its own error. An account that fits should score about 39.

| Account | Score | Typical miss, in magnitudes |
| --- | --- | --- |
| Matter and dark energy, in the shares measured from the sky's oldest light | 55 | 0.036 |
| Matter alone | 1,469 | 0.185 |
| Matter and dark energy, with the share that fits the supernovae best: 0.715 | 50 | |

A magnitude is the astronomers' measure of brightness, and 0.185 of one is a difference of 19% in brightness. The
errors used here are the statistical ones alone, without the errors the sample shares between bins, so the scores
are a little harsher than a full treatment would give.

Matter alone fails plainly. Set to agree with the nearest supernovae, it has the farthest bin 0.60 magnitudes too
bright, which is eight times the error on that bin. Matter with dark energy fits to about the supernovae's own
errors.

The supernovae choose a share of 0.715 for dark energy, and allow 0.705 to 0.725. The sky's oldest light gives
0.685 ([Planck Collaboration, 2018](https://arxiv.org/abs/1807.06209)). The published analysis of this sample,
which includes the shared errors, gives 0.70 with an error of 0.02, so the two measurements agree.

So the flow that the model's rule gives for a universe with dark energy is the flow that the supernovae ask for.
That is no surprise, because the flow is the standard account in other words. It was worth checking that the
simulator, given only that flow, gives the light the right reddening and the right faintness.

## Light from where space outruns it

Far enough away, the flow is faster than light. Today that distance is 14.5 billion light years. In the past the
universe grew faster, and the distance was smaller.

Take a source whose light reaches us today. When it sent that light it was closer to us than the distance the
light has since crossed, by the factor $(1+z)$, and space where it sat was flowing away from us at $H$ times its
distance. For every source redder than 1.59, that flow was faster than light.

| Light reddened by | Sent at | From this far away | Where space flowed away at | Its furthest from us |
| --- | --- | --- | --- | --- |
| 0.5 | 8.59 billion years | 4.24 billion light years | 0.39 of the speed of light | where it started |
| 1 | 5.85 billion years | 5.55 billion light years | 0.68 | where it started |
| 2 | 3.27 billion years | 5.78 billion light years | 1.21 | 5.85 billion light years |
| 5 | 1.17 billion years | 4.32 billion light years | 2.47 | 5.85 billion light years |
| 10 | 0.47 billion years | 2.86 billion light years | 4.04 | 5.85 billion light years |

In each case the simulator starts the light at the distance in the table, aimed at us, and follows it. Each path
ends on us today, to within a millionth of its starting distance.

Light aimed at us moves through space at the speed of light, and space carries it the other way at the speed $u$.
Where the flow is faster than light, the light loses ground. The light sent at 0.47 billion years starts 2.86
billion light years away and is carried outward for 3.6 billion years, until it is 5.85 billion light years from
us. It is saved by the slowing of the universe. The flow at any one distance falls as time goes by, so the place
where the flow is as fast as light moves outward. At 4.06 billion years that place catches up with the light. From
then on the light gains ground, and 9.7 billion years later it arrives.

The last three rows share their furthest distance and the moment they reach it. They are one path. Everything we
see along one line of sight sent its light down the same track, and the earliest light has been on that track the
longest.

A black hole's horizon is different, although it is made the same way. Its flow is steady, so the place where the
flow is as fast as light never moves, and light inside it never gains ground.

## The run to watch

The picture shows distance from us across, in megaparsecs, and time upward. One thousand megaparsecs is 3.26
billion light years. The clock under the picture gives the time since the Big Bang. Press play.

<iframe src="../../viewer/index.html?player&run=../runs/universeLight/universeLight.full.json" width="100%" height="600" loading="lazy" title="Light across the expanding universe"></iframe>

*Solid lines in four colours: light that reaches us today from four sources, reddened by 0.5, 1, 2 and 5. Dashed lines in the same colours: the sources themselves, moving with space. Gold and pink: light sent towards us today from 8.3 and from 18.4 billion light years away.*

The dashed lines are paths of space. Each starts where its source was when it sent the light that we see today,
and they fan out to the right, faster and faster as dark energy takes over. The four solid lines run together
into one track, which bulges out to 5.85 billion light years, 1,790 megaparsecs, before it turns in to us.

The gold and pink lines show the other horizon. Light sent today from 8.3 billion light years away reaches us
after another 12 billion years. Light sent today from 18.4 billion light years away never does. It is carried
outward faster than it can come in, and here nothing will save it, because with dark energy the flow at a fixed
distance stops slowing and settles to a steady rate.

## The two horizons

| As distances today | With dark energy | With matter alone |
| --- | --- | --- |
| The furthest place whose light has reached us | 47.0 billion light years | 29.0 billion light years |
| Where space flows away at the speed of light | 14.5 billion light years | 14.5 billion light years |
| The furthest place from which light sent today will ever reach us | 16.7 billion light years | no limit |

The first row is larger than the age of the universe times the speed of light, because the places that sent the
earliest light have been carried away since. The full account, which also counts the radiation of the early
universe, gives a little less. This study leaves the radiation out.

The last row is dark energy's doing. In the far future the flow becomes steady, $u = H_\Lambda x$, and the limit
settles at the place where that flow is as fast as light, 17.5 billion light years away. That is the horizon whose
temperature [If Space Were Dark Energy](dark-energy-space.md#the-far-horizons-glow) measured.

## What it comes to

**The simulator needed nothing new.** The rule that moves a particle or a ray of light through flowing space, with
the flow $u = H(t)x$ put in, gives the reddening, the faintness of far sources, and the way light escapes from
space that outruns it. Each agrees with the exact sums to a part in a million or better.

**The flow that the model's rule gives is the one the supernovae ask for.** Matter alone misses them badly. Matter
with dark energy fits them.

**It explains nothing that was not explained.** The flow is the standard expanding universe written as a flow of
space. The density of dark energy was put in at its measured value, as before.

## What was not done

- **The radiation of the early universe.** The universe here holds matter and dark energy only. That is a good
  account back to a reddening of a few hundred, and a poor one before.
- **The sky's oldest light.** The pattern in the cosmic microwave background, and the matching pattern in how
  galaxies are spread, give dark energy's share more precisely than the supernovae do. Neither was looked at.
- **The supernovae's shared errors.** The 40 bins were treated as independent.
- **Lumps.** The matter is spread perfectly evenly. [A Halo That Forms](forming-halo.md) puts one lump in it.

!!! example "Going further"
    - [Black Holes](../part1/black-holes.md): the horizon of a steady flow, which light does not escape.
    - [Scolnic and others, The complete light-curve sample of spectroscopically confirmed SNe Ia from Pan-STARRS1 and cosmological constraints from the combined Pantheon sample](https://arxiv.org/abs/1710.00845): the supernovae used here.
    - [Davis and Lineweaver, Expanding confusion](https://arxiv.org/abs/astro-ph/0310808): the horizons of the expanding universe, and light from places that recede faster than light.

*The code: studies/universe_light.py. Its paths use the engine's midpoint rule on a flow with flat space and the
flow's own time, with each step 0.002 of the time since the Big Bang, and they agree with the paths at half that
step to a part in a million.*
