# Two Flows at Once

!!! detour "Detour"
    Both bodies' flows kept everywhere, as two streams or as two waves. It reaches the same physics by a longer road: light follows general relativity's path in either stream, and nothing that could be measured changes.

!!! abstract "Key points"
    - Round two bodies every place lies in two flows, one bound for each body. They cannot be added as flows, but each can be kept everywhere as a *stream*, and the two can be added as waves.
    - With both streams kept, no space is made at the seam. Each stream's amount is kept straight through it.
    - Light carried by either stream alone follows general relativity's path. So the two streams are two descriptions of one spacetime, and keeping both adds nothing that could be measured.
    - Part 2's model is not quite indifferent to the choice of stream. The simulation's seam picks the better one at each place.
    - If each body takes in space in proportion to its mass, the two streams are exactly equal where the two bodies' pulls cancel, which is where the simulation draws its seam.
    - The mathematics is known from cosmology, where it is used for matter whose streams cross.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Reading a Flow](../appendix-d/reading-a-flow.md): what slope, spreading and swirl mean for a flow.
    - [Clocks and Coordinates](../appendix-d/clocks-and-coordinates.md): whose clocks set the time, and what does not depend on the choice.

## The question

Round two bodies every place lies on two paths of things falling from rest far away, one into each body
([Seams](../seams/index.md)). The model picks one of the two at each place, and the seam is where its choice
changes. Could it keep both instead, as quantum mechanics keeps both of two possibilities at once?

The short answer is that it can, and that doing so changes nothing that could be measured. The rest of this page
says what that means and what was learned on the way. [What Is Kept for Space](space-conservation.md) is the
background: it found that the two flows at a place share their speed and differ in their direction, and that a
density can be given to each flow that keeps its amount.

Everything here is for bodies at rest, in flat space unless it says otherwise, with two solar masses 200,000 km
apart, a distance called $D$.

## Flows do not add

The first thing to try is the mean of the two flows at each place, each weighted by its density.

![Two bodies, with arrows showing the mean of their two flows at each place. Far from the bodies the arrows are long and point inward. Between the bodies, and along the dashed line half way between them, the arrows are short and point along that line towards the bodies' axis. There is no line across which the arrows jump](images/meanflow.svg)

*The mean of the two flows. Each arrow's length is the mean flow's speed as a share of the escape speed there.*

The mean flow has no seam, but it is too slow to be the model's flow. On the plane half way between two equal
bodies it moves at 4% of the escape speed close to the line through them, 46% at 0.3 $D$ from the line, and 93% at
2 $D$. The model needs space to move at the escape speed, since that sets the rate of a clock held still. Each of
the two flows does. Their mean does not, because where the flows oppose each other they cancel. This is the same
failure as [2.A Added Flows](added-flows.md).

## Two streams

Instead, let each body's flow fill the whole of space, with its own density. There are then two *streams* at every
place, one bound for each body. The seam is no longer a boundary. It is only the surface on which the two streams
are equally far along.

### No space is made at the seam

A box across the seam shows what this changes. For the single flow, a cube 1,000 km across on the seam between two
equal bodies has 3.79 box-fulls of space appearing in it every second
([What Is Kept for Space](space-conservation.md#a-box-across-the-seam)). For each stream:

| Through a cube 1,000 km across, centred on the seam | In (units of space a second) | Out | Out less in, as a share |
| --- | --- | --- | --- |
| Two equal bodies, either stream | 4.8954 × 10¹⁸ | 4.8954 × 10¹⁸ | 4 × 10⁻¹¹ |
| Ten to one, the heavy body's stream | 1.9827 × 10¹⁹ | 1.9827 × 10¹⁹ | 9 × 10⁻¹² |
| Ten to one, the light body's stream | 1.3574 × 10¹⁹ | 1.3574 × 10¹⁹ | 5 × 10⁻¹¹ |

*(The same to eight digits with 3 and with 4 points along each side of the cube, and at two step sizes.)*

Each stream comes in from far away, passes through the seam and goes on to its own body, with its amount kept all
the way. The space that the single flow seems to make at the seam is the far body's stream, which the single flow
stops counting there. This also disposes of the difficulty that [What Is Kept for Space](space-conservation.md)
ended on, that for unequal bodies no density agrees on both sides of the seam. Nothing needs to agree, because
neither stream ends there.

### The strength of one stream against the other

For equal bodies the two streams are equal by symmetry. For unequal bodies their relative strength is a free
number, which the single flow does not have. One rule sets it.

**Let each body take in space at a rate in proportion to its mass.** For one body alone this has a simple meaning:
the current of space, its density times its flow, is then the body's pull $\mathbf g$ times a constant that is the
same for every body. With this rule, the two streams are exactly equal at one place: the point between the bodies
where their pulls cancel.

| Heavy body's mass, over the light body's | The heavy stream's density over the light stream's, where the pulls cancel |
| --- | --- |
| 2 | 1.000007 |
| 10 | 1.000046 |
| 100 | 1.000380 |

*(From volumes followed down each stream, 0.001 $D$ off the line through the bodies. The differences from 1 come
from being off the line. On the line the formula below gives 1 to nine digits.)*

That point is where the simulation draws its seam. So the rule ties the two streams to the single flow's own seam:
they balance at the one point the seam is pinned to. Away from that point they do not. Along the ten to one pair's
seam the heavy stream is 1.02 times the light one near the line, 1.63 times at 0.3 $D$ from it, and 5.68 times at
1 $D$.

**Why it is exact.** The paths of things falling from rest round two bodies can be worked out exactly in a special
pair of coordinates, and in those coordinates the line between the bodies is measured by a quantity $\eta$ that
runs from −1 at one body to +1 at the other. For paths close to the line, each stream's density at a place on it
depends on how far that place is from the stream's own body, measured by the integral

$$
I = \int \frac{d\eta}{2\sqrt{\big[(M_0 + M_1) + (M_1 - M_0)\,\eta\big]\,(1 - \eta^2)}}
$$

taken from that body to the place. With intake in proportion to mass, the heavy stream's density over the light
stream's is $\sinh^2(k I_1)/\sinh^2(k I_0)$, where $I_0$ and $I_1$ are the integrals from each body and
$k = \sqrt{2(M_0 + M_1)}$. The two streams balance where $I_0 = I_1$, the half-way point of the integral. A change
of variable shows that the integral is symmetric about the place where the distances to the two bodies are in the
ratio $\sqrt{M_0/M_1}$, which is exactly where the pulls cancel. So the point where gravity vanishes is the true
middle of the line, in the coordinate that the paths themselves pick out. The formula agrees with volumes followed
down each stream to 4 parts in 100,000 at other places on the line, and with a thirty-digit integration of the
paths to nineteen digits where the pulls cancel.

**The streams' combined current is nearly the pull.** With the same rule, the two streams' currents added together
point along Newton's pull to within a degree or two between and around the bodies, and are 1% to 7% smaller in
size. The combined current vanishes where the pull vanishes, but it is not the pull: the pull has no swirl and the
current has a little.

One other way of setting the strength was tried and fails. The two streams together do not arrive evenly from all
directions far away, whatever their strengths, because each stream is brightest along its own tail. The light
body's stream is seven times denser behind the heavy body than on its own side.

## Light carried by one stream alone

If both streams fill the whole of space, a thing moving through it could be carried by either. Does it matter
which? Here light is sent past both bodies with the whole of space taken as one body's stream, so that the other
body has no region of its own. That is the seam's constant put past its limit
([Where a Seam Can Be](../seams/where.md#the-limit)). Each path is compared with general relativity from the same
start, over about 1.4 million km.

| Light, past two equal bodies | With the simulation's seam | All space the left body's stream | All space the right body's stream |
| --- | --- | --- | --- |
| **In Part 2's model, with space curved** | | | |
| Along the line's direction, 0.2 $D$ from it | 24 m | 837 m | 1,043 m |
| Across the line, between the bodies | 33 m | 41 m | 33 m |
| Across the line, behind the left body | 11 m | 11 m | 40 m |
| **With general relativity written exactly in the flow's time** | | | |
| Along the line's direction, 0.2 $D$ from it | 2.3 m | 2.0 m | 2.3 m |
| Across the line, between the bodies | 0.7 m | 0.5 m | 0.7 m |
| Across the line, behind the left body | 1.0 m | 1.0 m | 2.1 m |

*(Furthest distance from general relativity's path. The midpoint rule, with steps of 2 and 1 milliseconds. The first
block is at the longer step and changes by less than 1% at the shorter, apart from the figures of tens of metres.
The second block is at the shorter step, where each figure is about a quarter of what it is at the longer: it is
the step's own error.)*

For the ten to one pair, in Part 2's model, the first path is 125 m out with the simulation's seam, 1.8 km out with
all space the heavy body's stream, and 28 km out with all space the light body's stream. In the exact form all
three are within 35 m.

- **Either stream alone gives general relativity's paths.** With general relativity written exactly in the flow's
  time, light follows the same path whichever body's stream carries it, to the accuracy of the arithmetic. The two
  streams are two descriptions of the same thing.
- **No crossing rule is needed, except at a tail.** A stream that fills all of space has no seam but its own tail,
  behind the other body. The rule is needed only there, or to change from one stream to the other part of the way.
- **Part 2's model is not indifferent to the choice.** A path that passes a body carried by the other body's stream
  is out by up to a kilometre for equal bodies, and by 28 km when the light body's stream is used past the heavy
  body. This is the shortcut found in
  [Where a Seam Can Be](../seams/where.md#a-body-in-the-other-bodys-flow): the model is good where the flow runs
  along the pull, and each body's own stream does that best near its own body.

So the seam is not needed for the physics. Its practical job is to keep each body in the stream that Part 2's
shortcut suits.

## The two streams as waves

Each body's flow is the slope of a quantity $S$, and $S$ obeys one rule: the square of its slope is twice the depth
of the potential. That rule is not linear, so the sum of two solutions is not a solution. But it is the short-wave
limit of an equation that *is* linear, a wave equation:

$$
-\frac{\kappa^2}{2}\,\nabla^2\psi \;-\; U\,\psi \;=\; 0
$$

Here $U$ is the depth of the potential, and $\kappa$ is a constant with the same units as $S$. A wave of the form
$\psi = \sqrt{\rho}\;e^{-iS/\kappa}$ solves it where its wavelength is short, if its phase $S$ obeys the flow's rule
and its strength $\rho$ is the density that keeps the amount of space. So each stream is one wave, and two waves
can be added.

In quantum mechanics this is the equation of a particle of mass $m$ with no energy to spare, and $\kappa$ is
Planck's constant divided by $m$. The flow model has no such constant. Without one the wave is a piece of
mathematics that fits, and nothing about it could be observed.

### How good the waves are

**One body.** Round one body the wave falling in from rest far away is known exactly. Its density exceeds the
flow's, and its speed falls short of the escape speed, each by $3/(8z^2)$, where $z = S/\kappa$ is about $4\pi$
times the distance in wavelengths. That is 0.004% at $z = 100$ and 0.4% at $z = 10$. Its inward current is kept to
16 digits at any wavelength.

**Two bodies.** Putting a stream's wave into the wave equation leaves one term over. As a share of the wave it is
$q/k^2$, where $q = \nabla^2\sqrt\rho/\sqrt\rho$ says how sharply the stream's density is bent and $k$ is $2\pi$
over the wavelength. Cosmologists call this term the quantum pressure.

| Place, two equal bodies | Stream | $q$ times the square of the distance to the nearer body | Longest wavelength that keeps the error under 1% (km) |
| --- | --- | --- | --- |
| One body alone, for comparison | | −0.1875 | 1.45 times the distance to it |
| On the seam, 0.3 $D$ from the line | either | −0.084 | 253,000 |
| 0.05 $D$ from the left body | left body's | −0.193 | 14,200 |
| | right body's | +0.083 | 21,500 |
| Behind the left body, 0.01 $D$ from the line through the bodies | right body's | +224 | 2,520 |

*(Round one body $q$ is exactly $-3/(16r^2)$, and the run gives −0.18750. The other figures are the same to five
digits at two step sizes and two spacings of the differences, except the last, which changes by 0.5%.)*

The waves are good wherever the wavelength is short beside the distance to a body, and best on the seam, where $q$
is less than half its one-body value. They fail in one place: each stream's tail.

### The wave at the tail

Behind the left body, the right body's stream has two sheets at every place: paths that have already crossed the
line through the bodies and are leaving it, and paths still coming in to cross it. Close to the line each sheet's
density goes as one over the distance from the line. Rays that meet on a line in this way make a focus, and simply
adding the two sheets' waves gives an infinite brightness there. Wave theory has a standard remedy, a wave built
from the same two sheets whose brightness across the focus follows a Bessel function (Berry, 1969).

![A graph of brightness against distance from the line through the bodies, out to a quarter of D. A dashed red curve, the two sheets as rays, shoots up without limit as the distance goes to zero. A solid blue curve, the wave that stays finite, starts at 2 on the line, falls to zero near 0.12 D, and rises to a second, lower hump near 0.2 D. A faint dashed level line at 1 marks the left body's own stream](images/tailwave.svg)

*The brightness of the right body's stream across its tail, 0.3 $D$ behind the left body, for a wavelength of about
a quarter of $D$.*

| Wavelength (km) | Distance from the line, in wavelengths | Error of the two sheets' waves added | Error of the wave that stays finite |
| --- | --- | --- | --- |
| 47,700 | on the line | 45 times the wave itself | 0.22% |
| | 0.41 | 1.3% | 0.08% |
| | 1.1 | 0.12% | 0.015% |
| 4,770 | on the line | 33 times | 0.003% |
| | 0.42 | 1.1% | 0.001% |

*(By fourth-order differences in three dimensions, with 24 points to a wavelength. The sheets' densities are the same
to seven digits at two step sizes.)*

The finite wave solves the wave equation right across the tail, and beyond about one wavelength from the line the
rays agree with it. Its brightness on the line is finite and goes as one over $\kappa$, so it doubles when the
wavelength halves. Round the line there are rings. So the tail, which for a single flow is a second seam, is for a
wave a bright line with rings round it. A body directly between a source of light and an observer does the same
to the light.

### The fringes

Where two waves are in step they add, and where they are out of step they cancel, which makes a pattern of bright
and dark bands called fringes. The two streams' waves are in step wherever $S_0 - S_1$ is a whole number of
wavelengths. Those are the curves on which a seam can be put ([Where a Seam Can Be](../seams/where.md)).

![Two bodies with a family of blue curves round and between them, and a thick dashed straight line half way between. Near the dashed line the curves are open and bend gently away from it. Further towards each body they close into egg shapes round that body](images/flowfringes.svg)

*The places where the two streams' waves are in step, for a wavelength that puts 25 fringes on the line between the
bodies. Each curve is a possible seam, and the simulation's seam is the middle one.*

This is true by construction, since a seam is defined as a curve on which $S_0 - S_1$ is constant. It is a way of
seeing the seams, not a new fact about them. What it shows is that the seam's free constant is the phase between
the two waves, and that the pair of waves has every possible seam at once, with none of them special. The fringes
are fully dark where the two streams are equally dense: all along the seam for equal bodies, and for unequal
bodies at the point where the pulls cancel.

## What it means

**For space, it is a way of not choosing, and nothing more.** Each stream is a family of falling clocks, and
general relativity allows either family to set the time
([Clocks and Coordinates](../appendix-d/clocks-and-coordinates.md)). Keeping both streams is keeping both
descriptions. The run with light shows that they agree, so there is nothing for the two to disagree about and no
fringe that an instrument could find. A superposition of two descriptions of one thing is that one thing.

**For matter, it is simply true.** A particle that falls from rest far away, treated by quantum mechanics, is a
wave of exactly this kind, to the accuracy of Newton's gravity. Round two bodies its wave has both branches, and
its fringes lie along the family of seams. For an electron between the two test bodies they would be about
2 × 10⁻¹⁰ m apart.

**It tells us what a seam is.** The single flow keeps, at each place, the stream that arrives first. That is a
standard way of choosing one solution where there are several, and the crease it leaves is the seam. The other
standard way is to keep them all, and then there is no crease. The seam belongs to the first choice.

**It tells us something about Part 2's model.** That model's paths depend a little on which stream carries them,
which general relativity's do not. The dependence is the shortcut in how Part 2 slows its flow, and it is large
only where a body sits in the other body's stream. With the flow's correction for bodies at rest put in, it goes
away: light then follows general relativity's path in either stream, with clocks still slowed only by their speed
([Where a Seam Can Be](../seams/where.md#with-the-flow-corrected)).

## Where this has been seen before

None of the mathematics here is new. [References](../appendix-c/references.md#prior-work) lists the sources.

**Cosmology: matter whose streams cross.** This is the closest match. Cold matter in the early universe is
described as dust moving with a flow that has a potential, as the flow of space is here, and the description breaks
down where streams of the dust cross.

| In cosmology | What it does where streams cross | On this site |
| --- | --- | --- |
| The adhesion model | Adds a viscosity that cancels the motion across the crossing, so one stream is kept at each place with a sharp boundary | The single flow and its seam |
| Following every stream | Keeps all the streams, each with its own density | Two streams, each going straight through the seam |
| The Schrödinger method | Replaces the dust by a wave whose phase is the flow's potential and whose strength is the density | The two streams as waves |

The construction is the same as here, down to the leftover term (Coles and Spencer, 2003; Uhlemann, Kopp and Haugg,
2014). Where the wavelength is short, the wave is "the superposition of plane waves each of which represent
different velocity streams" (Davies and Widrow, 1996). The constant is a free parameter there too. It is not
Planck's constant, and it sets the finest detail the wave can describe. Two things differ. Cosmologists smooth the
wave over a few wavelengths and treat the fringes between streams as noise, and their matter makes the gravity it
moves in, where here the "matter" is space and the gravity is given.

**Computing waves.** The equation each flow obeys is the one used for the travel time of sound, light and
earthquake waves. Runborg (2000) notes that it has "no superposition principle", and that its standard solution
keeps only "the phase corresponding to the first arriving wave". The seam is a crease of that kind.

**A focus on a line.** The wave used at the tail is Berry's (1969) uniform approximation for a glory, the bright
spot where scattered rays meet on a line. Gravitational lensing has the same thing: behind a point mass there are
two images a quarter turn of phase apart, and on the line the wave limits the brightness to about the lens's mass
divided by the wavelength (Takahashi and Nakamura, 2003).

**Space in two states at once.** Work on quantum gravity asks what happens when a mass is in two places at once,
so that there are two different spacetimes. Penrose argued that such a state cannot last. In Christian's (1998)
account, the trouble is that points in the two spacetimes cannot be matched up, and he adds that where the two
differ only by a change of coordinates the trouble goes away. Giacomini and Brukner (2020) build an equivalence
principle for such states. They note that two fields related by a change of coordinates may still not be
equivalent, but the reason they give is "a test particle, which could become entangled with the gravitational
field". That needs a quantum particle correlated with which description holds. The two streams here are two
classical descriptions of one classical spacetime, with nothing quantum in them, so the caution does not apply.

**Not found.** A search turned up no treatment of the river model's flow as the phase of a wave, and no use of the
Schrödinger method for a flow of space. That is one search and not a survey.

**What was read.** Read directly, in the passages that bear on this page: Runborg, Berry, Takahashi and Nakamura,
and Giacomini and Brukner. Read in the first two thirds or so, with the rest only in summary: Uhlemann, Kopp and
Haugg; Davies and Widrow; Coles and Spencer; Short and Coles; Christian. Not obtained: Widrow and Kaiser's 1993
letter, which first proposed the Schrödinger method and is known here through Davies and Widrow, and Penrose's
own 1996 paper, known through Christian.

## What has not been done

- **The waves and the tails for unequal bodies.** The wave equation's error and the wave at the tail were measured
  for equal bodies only, and the tail at one distance behind the body.
- **Both sheets of a stream behind the other body.** Each stream meets itself on its tail, so beyond it the stream
  is itself two streams. Only one has been followed in the figures for the combined current.
- **Curved space, moving bodies, and a white body beside a black one.**

*The code: studies/flow_superposition.py. The densities come from a volume followed down each flow by a
fourth-order Runge–Kutta step, each step 0.01 and 0.005 of the distance to the nearer body divided by the flow's
speed. The exact wave round one body uses mpmath's Hankel functions, and the wave at the tail its Bessel functions.
Light is stepped by the midpoint rule.*
