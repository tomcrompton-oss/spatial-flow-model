# Special Relativity

!!! abstract "Key points"
    - Light has the same speed for everyone, however they are moving. Special relativity is what follows from that.
    - A moving clock runs slow, by the factor $\sqrt{1 - v^2/c^2}$.
    - Two people moving past each other do not agree on which distant events happen at the same time.
    - Nothing can be pushed up to the speed of light, and mass is a form of energy.
    - Special relativity has no gravity in it. This site's model gets gravity by letting space itself move.

## Two starting points

Special relativity is Einstein's theory of 1905. It rests on two statements.

1. **The laws of physics are the same for everyone moving steadily.** In a train running smoothly on straight
   track, with the blinds down, no experiment tells you whether the train is moving. There is no such thing as
   being "really" at rest.
2. **Light has the same speed for everyone.** Measure the speed of a flash of light and you get
   299,792 kilometres per second, written $c$, whether you are moving towards the lamp, away from it, or not at
   all.

The second statement is the strange one. If a car passes at 100 km/h while you drive at 60, you see it gain on you
at 40. Light does not behave like that. Chase a flash of light at half the speed of light and it still leaves you
at the full speed of light. That has been measured many times. For it to be true, moving observers must disagree
about time and distance, and special relativity says by exactly how much.

## Moving clocks run slow

The simplest clock to think about is two mirrors with a flash of light going back and forth between them. Each
round trip is one tick.

![Left, a light clock at rest: two mirrors a distance L apart, with light going straight up and back. Right, the same clock seen moving past at speed v: the mirrors are drawn at three positions, and the light goes up along one slanting line and down along another, a longer path than straight up and back](images/lightclock.svg)

*A light clock. At rest, the light goes straight up and back. Seen moving past, the same light travels a longer, slanting path at the same speed, so each tick takes longer.*

Watch that clock go past at speed $v$. The light now has to travel a slanting path, which is longer. But light
moves at the same speed $c$ for you as for the clock's owner. A longer path at the same speed takes more time. So
you see the moving clock tick slowly. Working through the triangle gives the amount. While a time $t$ passes on
your clock, the moving clock records a shorter time $\tau$:

$$
\tau = t\,\sqrt{1 - \frac{v^2}{c^2}}
$$

This is not a fault in the clock. Every clock moving with it, and every process, slows by the same factor,
including the ageing of anyone travelling with it.

| Speed | The moving clock's rate | In words |
| --- | --- | --- |
| an airliner, 250 m/s | slow by 3 parts in 10¹³ | 30 billionths of a second each day |
| a navigation satellite, 3.9 km/s | slow by 8 parts in 10¹¹ | 7 millionths of a second each day |
| a tenth of the speed of light | 0.995 | half a percent slow |
| half the speed of light | 0.866 | 13% slow |
| 90% of the speed of light | 0.436 | less than half the rate |
| 99% of the speed of light | 0.141 | about a seventh of the rate |

At everyday speeds the effect is far too small to notice, which is why nobody noticed it before 1905. It grows
quickly as the speed nears that of light.

The effect is the same both ways. The clock's owner sees *your* clock running slow by the same factor, because
from their point of view you are the one moving. That is not a contradiction, because of the next point.

## "At the same time" depends on who is asking

Suppose two lamps a long way apart flash, and you judge that they flashed at the same moment. Someone moving past
you, along the line between the lamps, will judge that one flashed before the other. Neither of you is wrong. In
special relativity there is no single answer to whether two events in different places happened at the same time.

Events at the same place are different: everyone agrees whether two things there happened together. So do
events that light or anything slower could have travelled between, which everyone puts in the same order. Cause
always comes before effect for everybody.

This matters a great deal on this site. A "moment", meaning all the events that happen at one time, is a choice
made by a family of observers, and different families make different choices. The site's model uses the moments
of observers who fall freely with space.

## Lengths, speeds and energy

Several other results follow from the same starting points.

- **Moving things are shortened.** A ruler moving past, end on, measures shorter by the same factor
  $\sqrt{1 - v^2/c^2}$. Its width is unchanged.
- **Speeds do not simply add.** Fire a bullet at half the speed of light from a ship moving at half the speed of
  light, and the bullet moves at 80% of the speed of light, not 100%. However the speeds are combined, the result
  is below $c$, and light itself always comes out at exactly $c$.
- **Nothing with mass reaches the speed of light.** The faster a thing goes, the more energy each further gain in
  speed costs, without limit.
- **Mass is energy.** A thing at rest has energy $E = mc^2$ just by having mass. Because $c^2$ is so large, a
  little mass is a great deal of energy.

## One thing everyone agrees on

Observers disagree about the time between two events and about the distance between them. They agree about one
combination of the two. For a clock that travels from one event to the other, that combination is simply the time
the clock itself records, called its *proper time*. A clock's own reading is a plain fact that every observer
accepts, however they are moving.

So relativity does not say that everything is relative. It says that time and distance, taken separately, depend
on the observer, and that what a given clock reads along a given journey does not.

## How we know

- **Fast particles live longer.** Particles called muons, made high in the atmosphere, should decay long before
  they reach the ground. They move at about 99.5% of the speed of light, their clocks run ten times slow, and
  they arrive in large numbers.
- **Clocks have been flown.** Atomic clocks carried round the world on airliners came back disagreeing with
  clocks left on the ground, by the predicted amounts.
- **Satellite navigation depends on it.** A navigation satellite's clock runs slow by 7 millionths of a second
  each day because of its speed. Left uncorrected, that alone would put positions out by about two kilometres a
  day.
- **Particle accelerators** are built on it, and would not work otherwise.

## Where the site uses this

Special relativity describes motion through space where there is no gravity. The site's model keeps special
relativity exactly as it is, and adds one thing: space itself moves.

- **A clock is slowed only by its speed through the space it is in**, by the factor above
  ([Special Relativistic](../part1/mechanics/special-relativistic.md)).
- **Light moves at $c$ through the space it is in.** If that space is flowing, the light is carried with it.
- **A clock held still near a body is moving through space**, because space is flowing past it at the escape
  speed ([Newton's Gravity](newtonian-gravity.md)). That is the whole of the model's account of why gravity slows
  clocks ([Hypothesis](../part1/hypothesis.md)).

Gravity proper is the subject of the next note, [General Relativity](general-relativity.md).
