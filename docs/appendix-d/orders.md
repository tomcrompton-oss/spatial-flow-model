# Orders of Approximation

!!! abstract "Key points"
    - In most places gravity is weak. A single small number says how weak: about a hundred-millionth for the Earth's orbit.
    - General relativity's answer can be written as Newton's answer plus a series of corrections, each smaller than the last by that small number. Each step in the series is an *order*.
    - "To the first order beyond Newton" means Newton's answer and the first correction are right, and what is left over is smaller again by the same factor.
    - That is as far as the solar system's measurements can see. It is not enough close to a black hole.
    - The site also uses "order" for the size of other small things, and for how fast a simulation's error shrinks with its step.

## The small number

How strong is gravity at a place? One number answers it. Take the potential there
([Newton's Gravity](newtonian-gravity.md)) and compare it with the square of the speed of light:

$$
\epsilon = \frac{GM}{rc^2}
$$

This has no units. It is a pure number, and it is the same as half the square of the escape speed as a fraction of
the speed of light. For something in orbit it is also about $v^2/c^2$, the square of the orbit's speed as a
fraction of the speed of light. So it measures the strength of gravity and the speed of things moving in it at
once.

![A scale of powers of ten from ten to the minus ten on the left to one on the right. Dots mark the Earth's surface near ten to the minus nine, the Earth's orbit round the Sun at ten to the minus eight, Mercury's orbit just above it, the Sun's surface and a close pair of neutron stars near ten to the minus six, a neutron star's surface near 0.2, and a black hole's horizon at 0.5. An arrow to the left says weak: Newton's gravity is nearly exact. An arrow to the right says strong: every order matters](images/orderscale.svg)

*How strong gravity is in different places. Each mark to the left is ten times weaker.*

| Place | $\epsilon = GM/rc^2$ |
| --- | --- |
| The Earth's surface | 7 × 10⁻¹⁰ |
| The Earth's orbit round the Sun | 1 × 10⁻⁸ |
| Mercury's orbit | 2.6 × 10⁻⁸ |
| The Sun's surface | 2 × 10⁻⁶ |
| A close pair of neutron stars, such as the Hulse–Taylor pulsar | a few × 10⁻⁶ |
| A neutron star's surface | about 0.2 |
| A black hole's horizon | 0.5 |

Everywhere in the solar system the number is tiny. That is why Newton's gravity works so well, and it is what
makes approximation by orders possible.

## A series of corrections

When a number is small, its square is much smaller, and its cube smaller still. If $\epsilon$ is a hundred-millionth,
$\epsilon^2$ is a hundred-millionth of a hundred-millionth. So a formula with $\epsilon$ in it can often be
replaced by a simpler one that drops the higher powers, with hardly any loss.

Take the rate of a clock held still near a body, from [General Relativity](general-relativity.md). The exact
formula and its series are

$$
\sqrt{1 - 2\epsilon} \;=\; 1 \;-\; \epsilon \;-\; \tfrac12\epsilon^2 \;-\; \dots
$$

Each term is an *order*.

| Term | Its name | At the Sun's surface |
| --- | --- | --- |
| $1$ | No gravity at all: every clock runs at the same rate | 1 |
| $-\epsilon$ | The first correction | 2 parts in a million |
| $-\tfrac12\epsilon^2$ | The second correction | 2 parts in a million million |
| the rest | Higher orders | smaller again, by a factor of a million each time |

Keeping the first correction and dropping the rest gets the Sun's effect on a clock right to a few parts in a
million million. For most purposes that is the same as exact.

## The orders beyond Newton

The same thing can be done with the whole of general relativity. Its equations for how things move can be written
as a series in the small number.

| Order | What it contains | Its size, compared with Newton's effect |
| --- | --- | --- |
| Newton | Newton's law of gravity: ellipses for orbits, no effect on clocks, no bending beyond the Newtonian amount | 1 |
| The first order beyond Newton | The slowing of clocks, the full bending of light, the turning of Mercury's orbit, the radar echo delay | $\epsilon$ |
| The second order beyond Newton | Corrections to all of those | $\epsilon^2$ |
| Two and a half orders beyond Newton | The loss of energy to gravitational waves | $\epsilon^{2.5}$ |

Physicists call this the *post-Newtonian* series, and the first order beyond Newton the *first post-Newtonian*
order. The site says "the first order beyond Newton".

Mercury shows the sizes. Newton's gravity from the Sun alone gives Mercury an ellipse that stays put. The first
order beyond Newton makes that ellipse turn by 43 seconds of arc each century, out of the 538 million seconds of
arc that Mercury travels round the Sun in that time: about 8 parts in 100 million, which is three times Mercury's
$\epsilon$. The second order would add roughly a millionth of a second of arc each century, far below anything
that can be measured.

The half order in the last row looks odd. It is there because gravitational waves depend on an odd power of the
speed, $(v/c)^5$, and $\epsilon$ counts as $(v/c)^2$. Although it is a high order, its effect builds up orbit after
orbit, so it can be measured in a close pair of neutron stars ([Part 5](../part5/index.md)).

## What the site claims

For one body, the site's model is general relativity exactly, at every order, and it is tested close to a black
hole, where $\epsilon$ is not small ([Part 1](../part1/hypothesis.md)).

For several bodies, the site claims general relativity **to the first order beyond Newton**. That means three
things.

- **Newton's answer is right.** Orbits are Newton's orbits to begin with.
- **The first correction is right.** Every effect in the second row of the table above comes out as general
  relativity gives it.
- **What is left over is of the second order.** The model and general relativity may differ by terms of size
  $\epsilon^2$ compared with Newton. In the solar system that is a part in 10¹⁶, and no measurement there can
  see it.

It does not mean the model is right near a pair of black holes about to collide. There $\epsilon$ is not small,
every order matters, and the series is no help. [What Is Still Open](../conclusion/still-open.md) lists what has
not been tested.

When a test on the site finds a small difference from general relativity, the first question is always which
order it belongs to. A difference of the second order is expected and is not a failure. A difference of the first
order means the model is wrong at the level it claims.

## How a test tells which order

The orders can be told apart by how a difference changes when gravity is made weaker. Halve the masses and
$\epsilon$ halves. A first-order effect halves with it. A second-order effect falls to a quarter, and a
third-order one to an eighth.

The site uses this more than once. In [Where a Seam Can Be](../seams/where.md#a-body-in-the-other-bodys-flow), a
difference of 1,040 metres falls to 130 metres when the flow's speed is halved, a factor of 8. That marks it as
depending on the cube of the flow's speed, one step beyond what the model there is built to get right.

## Two other uses of the word

The site uses "order" in two more ways, which are easy to mix up with the one above.

**Order in some other small quantity.** Any small number can be the basis of a series, not only $\epsilon$. The
site speaks of "the first order in the spin", meaning an effect in proportion to how fast a body spins, with the
square of the spin left out. It also speaks of orders in $u/c$, the flow's speed as a fraction of the speed of
light. Since $\epsilon$ is half of $(u/c)^2$, the counts differ: the first order beyond Newton is the *second*
order in $u/c$. The pages say which they mean.

**The order of a step.** A simulation moves things forward in small steps of time, and each step is slightly
wrong. The *order* of the stepping method says how fast that error shrinks as the step is made smaller.

| Method | Halving the step makes the error |
| --- | --- |
| A first-order step | half as large |
| A second-order step, such as the midpoint step the site uses | a quarter as large |

This has nothing to do with gravity. It is about the arithmetic. It matters because every number on the site
comes from a simulation, and a difference from general relativity could be the model's or could be the step's.
The site tells them apart by running each test again at half the step. If the number hardly changes, it has
*converged*, and what is left is the model's. [The Simulator](../appendix-a/simulator.md) describes the step.

| The phrase | The small thing | What it tells you |
| --- | --- | --- |
| "to the first order beyond Newton" | the strength of gravity, $GM/rc^2$ | how much of general relativity a model gets right |
| "to the first order in the spin", "in $u/c$" | the quantity named | which terms of a formula were kept |
| "a second-order step" | the simulation's step of time | how fast the arithmetic's error shrinks |
