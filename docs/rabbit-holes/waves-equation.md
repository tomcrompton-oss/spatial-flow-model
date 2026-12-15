# The Streams as Waves

*One of the pages of [Two Flows at Once](superposition.md), which says what the streams and waves are.*

!!! abstract "Key points"
    - The rule each flow obeys is the short-wave limit of a linear wave equation. Each stream is one wave, and waves can be added where flows cannot.
    - The wave's phase is the flow's potential, which is also the offset of the falling clocks. Its strength is the stream's density.
    - The waves are good wherever the wavelength is short beside the distance to a body. They fail at one place, each stream's tail.
    - At the tail a standard wave stays finite where the rays' brightness is infinite. The tail becomes a bright line with rings round it.
    - Where the two waves are in step there are fringes, and the fringes are the curves on which a seam can be put.

Everything here is for bodies at rest, in flat space unless it says otherwise, with two bodies of a solar mass
200,000 km apart, a distance called $D$.

## The wave equation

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

## The phase

The phase of a stream's wave is $S$ divided by $\kappa$, and $S$ is a quantity the site has met in three forms.

- **It is the flow's potential.** The flow is the downhill slope of $S$, and its speed is the escape speed. $S$ is
  counted outward from the stream's body. Round one body it is $2\sqrt{2GMr}$.
- **It is a time.** $S$ divided by $c^2$ is how far the clocks that fall with the stream have run ahead of clocks
  held still, to the first order ([Clocks and Coordinates](../explanatory-notes/clocks-and-coordinates.md)). So a
  wavefront is a surface on which the falling clocks all read the same, and the flow crosses the wavefronts at
  right angles. For bodies at rest, the clocks held still give general relativity's harmonic time
  ([The Waves and Harmonic Time](waves-harmonic-time.md)).
- **It is an action.** $S$ is the action of a thing falling from rest far away. The wave goes with those falling
  paths in the way that a wave of light goes with its rays.

Two things follow for one body. The wavelength is $2\pi\kappa$ divided by the flow's speed, so the fronts crowd
together towards the body, where the flow is fast ([How Long Is the Wave?](waves-wavelength.md)). And the pattern
stands still: a thing that falls from rest far away has no energy to spare, so the wave does not beat in time. The
fronts are fixed spheres, with space moving through them.

With two bodies each stream has its own phase, counted from its own body, and each phase can have any constant
added to it. The difference between the two constants is the one free number of the seam picture, as
[The fringes](#the-fringes) below shows.

The flow's correction for bodies at rest ([The Flow Corrected](../part2/corrected-flow.md)) is a small addition to
$S$, of 4 to 6 parts in 100,000. In the wave picture it is a small correction to the phase. That fits the reading
of the phase as a clock's offset, since the correction exists to make that offset right at the next order.

## How good the waves are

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

## The wave at the tail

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

## The fringes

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
