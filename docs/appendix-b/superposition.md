# Two Flows at Once

!!! note "A first look"
    This page is the start of an investigation, not a finished result. It reports what has been run so far and
    lists what has not.

!!! abstract "Key points"
    - The two bodies' flows cannot be added as flows. Their mean is too slow to be the model's flow.
    - They can be added as waves. The rule each flow obeys is the short-wave limit of a wave equation, and waves superpose.
    - Round one body the wave is known exactly. Its density and its flow are the model's, with a correction that vanishes as the wavelength shrinks.
    - With both flows present everywhere, no space is made at the seam. Each stream's amount is kept straight through it, for equal bodies and for a ten to one pair.
    - For unequal bodies the strength of one stream against the other is a free number. Letting each body take in space in proportion to its mass makes the two streams balance exactly where the bodies' pulls cancel, which is where the simulation draws its seam.
    - The two streams' waves solve the wave equation well wherever the wavelength is short beside the distance to a body. On the seam they do better than round one body.
    - At each stream's tail the rays come to a focus. The wave there is finite: a bright line with rings round it, which solves the wave equation to a fifth of a percent where the rays are wrong by factors of tens.
    - The places where the two waves are in step are exactly the curves on which a seam can be put.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Reading a Flow](../appendix-d/reading-a-flow.md): what slope, spreading and swirl mean for a flow.
    - [Clocks and Coordinates](../appendix-d/clocks-and-coordinates.md): whose clocks set the time, and what does not depend on the choice.

## The question

Round two bodies every place lies on two paths of things falling from rest far away, one into each body
([Seams](../seams/index.md)). The model picks one of the two at each place, and the seam is where its choice
changes. Could it keep both instead, as quantum mechanics keeps both of two possibilities at once?

[What Is Kept for Space](space-conservation.md) is the background to this page. It found that the two flows at one
place share their speed and differ in their direction, and that a density can be given to each flow that keeps its
amount.

## Flows do not add

The first thing to try is the mean of the two flows at each place, each weighted by its density.

![Two bodies, with arrows showing the mean of their two flows at each place. Far from the bodies the arrows are long and point inward. Between the bodies, and along the dashed line half way between them, the arrows are short and point along that line towards the bodies' axis. There is no line across which the arrows jump](images/meanflow.svg)

*The mean of the two flows. Each arrow's length is the mean flow's speed as a share of the escape speed there.*

The mean flow has no seam. But it is not the model's flow, because it is too slow:

| Place, for two equal bodies a distance $D$ apart | Escape speed (km/s) | Speed of the mean flow, as a share of it |
| --- | --- | --- |
| On the plane half way between them, 0.02 $D$ from the line | 2,303 | 4% |
| On that plane, 0.1 $D$ from the line | 2,282 | 17% |
| On that plane, 0.3 $D$ from the line | 2,134 | 46% |
| On that plane, 1 $D$ from the line | 1,541 | 83% |
| On that plane, 2 $D$ from the line | 1,135 | 93% |
| 0.25 $D$ left of the middle, 0.3 $D$ from the line | 2,245 | 70% |
| 0.14 $D$ from the left body | 3,294 | 92% |

The model needs space to move at the escape speed, since that is what sets the rate of a clock held still. Each of
the two flows does. Their mean does not, because where the two flows oppose each other they cancel. Half way
between the bodies they cancel completely across the seam and leave only the part along it. So a single flow made
by averaging fails in the same way as [2.A Added Flows](added-flows.md), which added the arrows and was discarded.

## Waves do add

Each body's flow is the slope of a quantity $S$, and $S$ obeys one rule: the square of its slope is twice the
depth of the potential. That rule is not linear, so the sum of two solutions is not a solution. But it is the
short-wave limit of an equation that *is* linear, a wave equation:

$$
-\frac{\kappa^2}{2}\,\nabla^2\psi \;-\; U\,\psi \;=\; 0
$$

Here $U$ is the depth of the potential, and $\kappa$ is a constant with the same units as $S$. A wave of the form
$\psi = \sqrt{\rho}\;e^{-iS/\kappa}$ solves it when its wavelength is short, if two things hold. Its phase $S$ must
obey the flow's rule. And its strength $\rho$ must be carried by the flow without loss, which is exactly the
density that keeps the amount of space ([What Is Kept for Space](space-conservation.md)).

So each body's flow, with its density, is one wave. Two waves can be added, and the sum is still a solution.

In quantum mechanics this is the equation of a particle of mass $m$ with no energy to spare, and $\kappa$ is
Planck's constant divided by $m$. The flow model has no such constant. That is the largest gap in this page, and
it is taken up at the end.

## One body: the exact wave

Round one body the wave falling in from rest far away is known exactly. It can be set against the flow.

| $z = S/\kappa$: the distance from the body is about $z/4\pi$ wavelengths | The wave's density, against the flow's $r^{-3/2}$ | The wave's flow, against the escape speed |
| --- | --- | --- |
| $z$ = 1,000 | greater by 3.7 × 10⁻⁷ | slower by 3.7 × 10⁻⁷ |
| $z$ = 100 | greater by 3.7 × 10⁻⁵ | slower by 3.7 × 10⁻⁵ |
| $z$ = 10 | greater by 0.37% | slower by 0.37% |
| $z$ = 3 | greater by 3.8% | slower by 3.7% |
| $z$ = 1 | greater by 26% | slower by 21% |

*(The exact wave is a Hankel function. Its inward current, times the square of the distance, is the same at every
distance to 16 digits.)*

- **Where the wavelength is short, the wave is the flow.** Its speed is the escape speed and its density is the
  one that keeps the amount of space, each to within $3/(8z^2)$.
- **The amount is kept exactly, at any wavelength.** What flows inward through one sphere flows through every
  smaller one.
- **Close in, where the wavelength is no longer short, the wave's flow is slower than the escape speed.** A wave
  cannot be squeezed without limit, and this is the first sign of it.

## Two bodies: each stream goes straight through the seam

For two bodies, let each body's flow, with its own density, fill the whole of space. There are then two streams at
every place, one bound for each body. The seam is no longer a boundary. It is only the surface on which the two
streams happen to be equally far along.

A box across the seam shows what this changes. This is the same box as in
[What Is Kept for Space](space-conservation.md#a-box-across-the-seam), where the single flow made 3.79 box-fulls of
space every second.

| For each stream, through a cube 1,000 km across, centred on the seam | In (units of space a second) | Out | Out less in, as a share |
| --- | --- | --- | --- |
| The left body's stream | 4.8954 × 10¹⁸ | 4.8954 × 10¹⁸ | 4 × 10⁻¹¹ |
| The right body's stream | 4.8954 × 10¹⁸ | 4.8954 × 10¹⁸ | 4 × 10⁻¹¹ |

*(The same to eight digits with 3 and with 4 points along each side of the cube, and at two step sizes.)*

**With two streams, no space is made at the seam.** Each stream comes in from far away, passes through the seam and
goes on to its own body, and its amount is kept all the way. The space that the single flow seems to make at the
seam is the far body's stream, which the single flow stops counting at the seam.

This also removes a difficulty that [What Is Kept for Space](space-conservation.md) ended on. For unequal bodies no
density could be made to agree on both sides of the seam. With two streams nothing needs to agree, because neither
stream ends there. The next section runs it.

## Unequal bodies

Everything above is for two equal bodies. Here the left body has ten times the mass of the right one.

**Each stream still goes straight through the seam.** The box is the same size as before, centred on the seam
60,000 km from the line through the bodies.

| For each stream, through a cube 1,000 km across, centred on the seam | In (units of space a second) | Out | Out less in, as a share |
| --- | --- | --- | --- |
| The heavy body's stream | 1.9827 × 10¹⁹ | 1.9827 × 10¹⁹ | 9 × 10⁻¹² |
| The light body's stream | 1.3574 × 10¹⁹ | 1.3574 × 10¹⁹ | 5 × 10⁻¹¹ |

*(The same to eight digits with 3 and with 4 points along each side of the cube, and at two step sizes.)*

So the claim holds. With two streams no space is made at the seam of an unequal pair either, and the mismatch of
densities across it does not matter, because neither stream stops there.

**But the two streams are no longer equal partners on the seam.** For equal bodies the two streams had the same
density all along the seam, so their fringes were fully dark there. For the ten to one pair they do not.

| On the simulation's seam, at this distance from the line | Heavy body's stream, over the light body's | Depth of the fringes | Mean flow, as a share of the escape speed |
| --- | --- | --- | --- |
| 0.05 $D$ | 1.02 | 1.00 | 12% |
| 0.3 $D$ | 1.63 | 0.97 | 62% |
| 1 $D$ | 5.68 | 0.71 | 94% |

*(With each body taking space in evenly from all round, at a rate in proportion to its mass. The densities are the
same to six digits at two step sizes.)*

The ratio of the two streams changes by a factor of more than five along the seam. Changing the relative strength
of the two streams multiplies every ratio by the same number, so no choice of strength makes them equal all along
it. Near the line through the bodies the two are equally dense at 0.264 $D$ from the middle, where the seam is at
0.262 $D$. That is close, but the surface of equal density is not a seam, and further out it parts from the seam
entirely. For unequal bodies the simulation's seam is no longer the place where the two streams balance.

**What sets the strength of one stream against the other?** For equal bodies symmetry settles it. For unequal
bodies it is a free number, which the single flow does not have. Two candidates were tried.

*Evenness far away fails.* The first idea was to choose the strength so that the two streams together arrive evenly
from every direction far away, as the flow round a single body does. It does not work, because neither stream is
even on its own.

| Direction far out, measured from the light body's side of the line | Heavy body's stream | Light body's stream |
| --- | --- | --- |
| 10° | 4.94 | 0.117 |
| 35° | 2.97 | 0.119 |
| 90° | 2.80 | 0.144 |
| 145° | 2.81 | 0.280 |
| 170° | 2.81 | 0.877 |

*(Each stream's density times the distance to the power 3/2, at 100 $D$ from the centre of mass. At 30 $D$ the
figures differ by up to a fifth. Checked at two step sizes at 30 $D$, where they agree to seven digits.)*

Each stream is brightest along its own tail. The heavy body's stream is nearly even, to about 6%, except towards
the far side of the light body, where the light body focuses it. The light body's stream is seven times denser
behind the heavy body than on its own side, and the heavy body bends it over a wide angle. No weighting evens the
two out.

*Intake in proportion to mass works.* The second idea is to let each body take space in at a rate in proportion
to its mass. That is the weighting used in the tables above, and it has a simple meaning for one body alone: the
current of space, its density times its flow, is then the body's pull $\mathbf g$ times a constant that is the
same for every body. With it, the two streams are equally dense at one particular place.

| Heavy body's mass, over the light body's | The heavy stream's density over the light stream's, where the two pulls cancel | The power of the mass that would make them exactly equal |
| --- | --- | --- |
| 2 | 1.000007 | 0.99999 |
| 3 | 1.000013 | 0.99999 |
| 10 | 1.000046 | 0.99998 |
| 30 | 1.000129 | 0.99996 |
| 100 | 1.000380 | 0.99992 |

*(Measured 0.001 $D$ off the line through the bodies. At 0.003 $D$ off it the differences from 1 are about three and
a half times larger, so they are the effect of being off the line and go to nothing on it. The same to six digits
at two step sizes.)*

**With intake in proportion to mass, the two streams balance where the two bodies' pulls cancel.** For mass
ratios from 2 to 100 the two differ there by between 7 parts in a million and 4 parts in ten thousand, and that
difference shrinks towards the line. No other power of the mass does it. The point where the
pulls cancel is the point the simulation's seam is drawn through. So the rule ties the two-stream picture to the
single flow's own seam: the streams are equal at the one point the seam is pinned to, and the fringes there are
fully dark. This has been found by measurement and not derived.

The rule has a second consequence, which is close but not exact. The two streams' currents can be added, and with
this weighting the sum is nearly the pull itself, times the same constant.

| Place, for the ten to one pair | The two streams' current, over the constant times the pull | Angle between them |
| --- | --- | --- |
| On the line, between the bodies | 0.98 to 0.99 | 0° |
| Above the middle, 0.3 $D$ from the line | 0.98 | 0.1° |
| 0.14 $D$ from the heavy body | 1.00 | 0.1° |
| 1 $D$ from the line | 0.96 | 1.2° |
| Far out, 3 $D$ from the line | 0.93 | 1.5° |

*(Away from the tails, where each stream has a second sheet that is not counted here.)*

The current of the two streams points along Newton's pull to within a degree or two between and around the bodies,
and is a few percent smaller. It vanishes where the pull vanishes. It is not the pull exactly: the two differ by
up to 8% far out, and by three degrees behind the heavy body. Both lose
nothing between the bodies and both are swallowed by each body in proportion to its mass, which is why they are so
alike, but the pull has no swirl and the current has a little.

So for unequal bodies the two-stream picture holds together, and there is a rule that sets its one free number:
each body takes in space in proportion to its mass. Why that rule should make the streams balance exactly where
the pulls cancel is not understood.

## How well the two waves solve the wave equation

Each stream's wave was built from its flow and its density, which makes it a solution only where the wavelength is
short. How short is short enough? Putting the wave into the wave equation leaves one term over, and its size, as a
share of the wave, is

$$
\text{error} \;=\; \frac{q}{k^2}, \qquad q = \frac{\nabla^2\sqrt{\rho}}{\sqrt{\rho}}
$$

where $k$ is $2\pi$ divided by the wavelength. So $q$ says how sharply the stream's density is bent, and the error
is that bend measured in wavelengths. The equation is linear, so the sum of the two waves is out by the sum of the
two errors.

| Place, two equal bodies | Stream | $q$ times the square of the distance to the nearer body | Longest wavelength that keeps the error under 1% (km) |
| --- | --- | --- | --- |
| One body alone, for comparison | | −0.1875 | 1.45 times the distance to it |
| On the seam, 0.05 $D$ from the line | either | −0.085 | 217,000 |
| On the seam, 0.3 $D$ from the line | either | −0.084 | 253,000 |
| On the seam, 2 $D$ from the line | either | −0.075 | 945,000 |
| 0.25 $D$ left of the middle, 0.3 $D$ from the line | left body's | −0.183 | 115,000 |
| | right body's | +0.080 | 173,000 |
| 0.05 $D$ from the left body | left body's | −0.193 | 14,200 |
| | right body's | +0.083 | 21,500 |
| Behind the left body, 0.1 $D$ from the line through the bodies | left body's | −0.201 | 88,700 |
| | right body's | +2.48 | 25,200 |
| Behind the left body, 0.01 $D$ from that line | left body's | −0.201 | 84,200 |
| | right body's | +224 | 2,520 |

*(Round one body $q$ is exactly $-3/(16r^2)$, and the run gives −0.18750. The other figures are the same to five
digits at two step sizes and two spacings of the differences, except the last two rows' right-hand stream, which
change by 0.5%. $D$ is 200,000 km.)*

- **On the seam the waves are better than round one body.** There $q$ is less than half the one-body value. The
  seam is the place the single flow has most trouble with, and the pair of waves has least.
- **Each stream's wave is as good as a lone body's near its own body.** The left body's stream has $q$ close to
  −0.19 times one over the square of the distance, everywhere on its own side.
- **The far body's stream is good too, except near its tail.** Close to the left body, the right body's stream is
  out by even less than the left body's own.
- **At the tail the wave built this way fails.** Behind the left body, the right body's stream is focused onto the
  line through the bodies. Its density rises as one over the distance from that line, and $q$ rises as a quarter
  of one over that distance squared: the run gives 0.248. The wave is within 1% only further than about 0.8 of a
  wavelength from the line, and is useless within a tenth of a wavelength of it.

The failure at the tail is the ordinary failure of rays at a focus. Rays predict an infinite brightness there, and
a true wave has a bright but finite one. So this is the place where a wave would differ most from a pair of flows,
and where the exact wave would be worth working out.

For the wavelength used in the diagram of fringes below, about a quarter of $D$, the waves are out by 0.04% on the
seam, by 2% at 0.05 $D$ from a body, and by 40% at 0.03 $D$ from the tail.

## The wave at the tail

Behind the left body, the right body's stream has two sheets at every place. One is made of paths that have
already crossed the line through the bodies and are leaving it. The other is made of paths that are still coming
in, about to cross. Both are part of the same stream, on its way round the left body to the right one. Close to
the line each sheet's density is 0.085 divided by the distance from the line, in units of $D$, and both run
across the line at 1,822 km/s.

Rays that meet on a line in this way make a focus. Simply adding the two sheets' waves gives an infinite
brightness on the line, which no wave has. Wave theory has a standard remedy: a wave built from the same two
sheets, whose brightness across the focus follows a Bessel function. It stays finite on the line, and away from the
line it turns back into the two sheets' waves.

![A graph of brightness against distance from the line through the bodies, out to a quarter of D. A dashed red curve, the two sheets as rays, shoots up without limit as the distance goes to zero. A solid blue curve, the wave that stays finite, starts at 2 on the line, falls to zero near 0.12 D, and rises to a second, lower hump near 0.2 D. A faint dashed level line at 1 marks the left body's own stream](images/tailwave.svg)

*The brightness of the right body's stream across its tail, 0.3 $D$ behind the left body, for a wavelength of about
a quarter of $D$.*

Both were put into the wave equation.

| Wavelength (km) | Distance from the line, in wavelengths | Error of the two sheets' waves added | Error of the wave that stays finite |
| --- | --- | --- | --- |
| 47,700 | on the line | 45 times the wave itself | 0.22% |
| | 0.04 | 116 times | 0.22% |
| | 0.13 | 36% | 0.21% |
| | 0.41 | 1.3% | 0.08% |
| | 1.1 | 0.12% | 0.015% |
| 4,770 | on the line | 33 times | 0.003% |
| | 0.42 | 1.1% | 0.001% |
| | 1.3 | 0.25% | 0.003% |
| | 4.1 | 0.03% | 0.003% |

*(By fourth-order differences in three dimensions, with 24 points to a wavelength. The sheets' densities are the same
to seven digits at two step sizes.)*

- **The finite wave solves the wave equation right across the tail.** It is good to a fifth of a percent at the
  longer wavelength, on the line and off it, where the rays are wrong by factors of tens. At a tenth of the
  wavelength it is about seventy times better again, close to the hundredfold that an error going as the wavelength
  squared would give.
- **Beyond about one wavelength from the line the two agree**, and either will do.
- **The brightness on the line is finite, and is set by the wavelength.** It is $2\pi$ times the speed across the
  line, times the sheets' density multiplied by distance, divided by $\kappa$. The run gives 10.956 against the
  formula's 10.956. So the brightness doubles when the wavelength halves, and becomes the rays' infinity only when
  the wavelength goes to nothing.
- **At this wavelength the far body's stream is twice as bright on the line as the near body's own.** The left
  body's own stream has a density of 5.43 there, and the right body's stream, focused by the left body, has 10.96.
  At a tenth of the wavelength it is twenty times as bright.
- **Round the line there are rings.** The brightness falls to nothing 0.12 $D$ from the line and rises again. These
  are fringes between the two sheets of one stream, and they have nothing to do with the other stream.

So the tail, which for a single flow is a second seam, is for a wave a bright line with rings round it. Lenses do
the same to light: a body directly between a source and an observer focuses the light on the line behind it. Here
the left body does it to the right body's stream.

## The fringes are the seams

Where two waves are in step they add, and where they are out of step they cancel. The result is a pattern of
bright and dark bands, called fringes. The two flows' waves are in step wherever $S_0 - S_1$ is a whole number of
wavelengths, that is, on the curves where $S_0 - S_1$ is constant.

Those are the curves on which a seam can be put ([Where a Seam Can Be](../seams/where.md)).

![Two bodies with a family of blue curves round and between them, and a thick dashed straight line half way between. Near the dashed line the curves are open and bend gently away from it. Further towards each body they close into egg shapes round that body](images/flowfringes.svg)

*The places where the two flows' waves are in step, for a wavelength that puts 25 fringes on the line between the bodies.
Each curve is a possible seam, and the simulation's seam is the middle one.*

- **The seam's free constant is the phase between the two waves.** Moving the seam is shifting one wave against
  the other, which slides every fringe along to the next one's place.
- **All the seams are there at once.** The single flow has to choose one of these curves. The pair of waves has all
  of them, as its fringes, and none is special.
- **The spacing of the fringes** is $2\pi\kappa$ divided by the difference between the two flows' velocities, which
  on the seam 0.3 $D$ from the line is 3,793 km/s. For the fringes there to be 1,000 km apart, $\kappa$ would be
  6 × 10¹¹ m²/s. For an electron, where $\kappa$ is Planck's constant over its mass, they would be about
  2 × 10⁻¹⁰ m apart.
- **The depth of the fringes** depends on how nearly equal the two streams' densities are. On the seam between
  equal bodies they are equal, and the dark bands are fully dark. A quarter of the way to one body the fringes are
  83% as deep, and close to a body, where that body's stream is far denser than the other's, 41%.

## What it might mean

**For matter, it is simply true.** The flow follows things that fall from rest far away. A particle that falls
from rest far away, treated by quantum mechanics, is a wave of exactly this kind, to the accuracy of Newton's
gravity. Round two bodies its wave has both branches, and its fringes lie along the family of seams.

**For space, it may be a way of not choosing.** Each stream is a family of falling clocks, and general relativity
allows either family to set the time ([Clocks and Coordinates](../appendix-d/clocks-and-coordinates.md)). Keeping
both streams is keeping both descriptions. Every measurement comes out the same in each, so there is nothing for
the two to disagree about, and no fringe that an instrument could find. On that reading the superposition adds
nothing physical. It only declines to draw the seam.

**It does not give a single flow.** A thing moving through the model needs to know how fast the space it is in is
moving. With two streams there are two answers at every place. The model's crossing rule is what converts between
them, and it would still be needed.

## Where this has been seen before

None of the mathematics on this page is new. Each piece of it is established in another field, and
[References](../appendix-c/references.md#prior-work) lists the sources. The accounts below are from reading the
papers, and they say where only part of a paper could be read.

**Cosmology: matter whose streams cross.** This is the closest match. Cold matter in the early universe is
described as dust moving with a flow that has a potential, as the flow of space is here. The description breaks
down where streams of the dust cross, because the flow then has more than one value at a place and the density
becomes infinite. Cosmologists have several ways of going on, and the flow model's choices line up with them.

| In cosmology | What it does where streams cross | On this site |
| --- | --- | --- |
| The adhesion model | Adds a viscosity that cancels the motion across the crossing, so one stream is kept at each place with a sharp boundary | The single flow and its seam |
| Following every stream | Keeps all the streams, each with its own density | Two streams, each going straight through the seam |
| The Schrödinger method | Replaces the dust by a wave whose phase is the flow's potential and whose strength is the density | The two flows added as waves |

Four things in that work bear directly on this page.

- **The construction is the same.** The wave is $\sqrt{\text{density}}$ times a phase given by the flow's potential
  over a constant, and it obeys a Schrödinger equation (Coles and Spencer, 2003; Uhlemann, Kopp and Haugg, 2014).
  The term that the flow's equations leave over is called the *quantum pressure* there. It is the quantity this
  page measures as $q$, and the same condition is given for neglecting it: the density must vary slowly on the
  scale of the wavelength.
- **Several streams are a sum of waves.** Where the wavelength is short, the wave is "the superposition of plane
  waves each of which represent different velocity streams" (Davies and Widrow, 1996). That is this page's two
  flows added as waves.
- **The constant is a free parameter.** It is not Planck's constant. It is chosen for convenience and sets the
  finest detail the wave can describe (Uhlemann, Kopp and Haugg; Davies and Widrow; Short and Coles, 2006). The
  dust is recovered as it goes to zero, though Uhlemann, Kopp and Haugg warn that the approach to that limit is
  not smooth. That is as honest an account as any of what $\kappa$ is here.
- **The density stays finite where streams cross.** "The density remains finite at shell-crossing" (Uhlemann,
  Kopp and Haugg), where the dust gives an infinity. The wave at the tail on this page is an instance of that.

There are also three differences.

- **The fringes are thrown away there.** Cosmologists want the matter's density, so they smooth the wave over a
  few wavelengths and treat the interference between streams as noise to be averaged out. On this page the
  fringes are the point, since they are the seams.
- **One variant keeps a single stream.** Short and Coles use a single wave as an alternative to the adhesion
  model, where the quantum pressure plays the part of the viscosity and prevents streams from crossing at all. So
  a wave does not by itself mean many streams. That depends on what it is built from.
- **The matter there is real.** It makes the gravity it moves in. Here the "matter" is space and the gravity is
  given.

**Computing waves: first arrivals and all arrivals.** The equation each flow obeys is the one used for the travel
time of sound, light and earthquake waves. Runborg (2000) puts the difficulty exactly as it arises here. The
equation has "no superposition principle". Its standard solution keeps, where the true wave has several phases,
only "the phase corresponding to the first arriving wave". And rays fail at a focus, "where the amplitude ...
blows up". His remedy is a set of equations for several phases at once, for which a sum of solutions is again a
solution. The seam is a crease of the first-arrival kind, and two streams are a many-phase solution.

**A focus on a line.** The wave used at the tail is Berry's (1969) uniform approximation for a *glory*, the bright
spot where scattered rays meet on a line. Reading the paper confirms the form used here: a Bessel function $J_0$
of half the difference of the two paths' actions, with a second term in $J_1$ that is needed away from the line
and vanishes on it. It also confirms that the brightness on the line goes as one over the constant, as the run
found. Gravitational lensing has the same thing. Away from the line behind a point mass there are two images, a
quarter turn of phase apart, and on the line the wave limits the brightness to about the lens's mass divided by
the wavelength (Takahashi and Nakamura, 2003). For a point mass alone the exact wave is known in closed form,
which is more than was used here.

**Space in two states at once.** Work on quantum gravity asks what happens when a mass is in two places at once,
so that there are two different spacetimes. Penrose argued that such a state cannot last. In Christian's (1998)
account of the argument, the trouble is that points in the two spacetimes cannot be matched up, so "a step forward
in time" does not mean the same thing in both. Christian adds that where the two differ only by a change of
coordinates the trouble goes away and the state is stable. That supports the reading above: two descriptions of
one spacetime are not two states. Giacomini and Brukner (2020) take the opposite view of whether such states can
exist, and build an equivalence principle for them. They add a caution that cuts the other way: even two
descriptions related by a change of coordinates "may not be equivalent" once a particle is correlated with which
one holds. That caution has not been followed up here.

**Not found.** A search turned up no treatment of the river model's flow as the phase of a wave, and no use of the
Schrödinger method for a flow of space. That is one search and not a survey.

**What was and was not read.** Read directly, in the passages that bear on this page: Runborg, Berry, and
Takahashi and Nakamura. Read in the first two thirds or so, with the rest only in summary: Uhlemann, Kopp and Haugg; Davies and Widrow; Coles and Spencer; Short
and Coles; Giacomini and Brukner; Christian. Not obtained: Widrow and Kaiser's 1993 letter, which is known here
through Davies and Widrow's account of it, and Penrose's own 1996 paper, known through Christian's.

## What has not been done

- **The tail further out and closer in.** The wave at the tail was tested at one distance behind the body. Close
  behind the body, where the wavelength is not short beside the distance to it, it has not been tried.
- **The exact wave close to the bodies**, where the wavelength is no longer short.
- **Why intake in proportion to mass balances the streams where the pulls cancel.** It was measured, not derived.
- **The waves and the tails for unequal bodies.** The wave equation's error and the wave at the tail were measured
  for equal bodies only.
- **The part of the current that comes from the fringes.** Where two waves overlap, the flow of their sum wiggles
  from fringe to fringe. Only its mean has been looked at.
- **Both sheets of a stream behind the other body.** Each stream meets itself on its tail
  ([Where a Seam Can Be](../seams/where.md#the-tail)), so beyond it the stream is itself two streams. Only one of
  them has been followed.
- **What $\kappa$ could be for space.** Nothing in the model supplies it. Without it the wave is a piece of
  mathematics that happens to fit.
- **Curved space, moving bodies, and a white body beside a black one.**

*The code: studies/flow_superposition.py. The densities come from a volume followed down each flow by a
fourth-order Runge–Kutta step, each step 0.01 and 0.005 of the distance to the nearer body divided by the flow's
speed. The exact wave round one body uses mpmath's Hankel functions, and the wave at the tail its Bessel functions.*
