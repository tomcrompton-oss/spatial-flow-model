# The Seven Dials

!!! abstract "Key points"
    - A clock runs slow by special relativity's factor for its speed through the space it is in, and for nothing else.
    - A clock held still on a body's surface is moving up through falling space at the escape speed, which gives general relativity's time dilation.
    - A clock that falls with the space from far away keeps the same time as a clock far away.
    - The same rule gives the rate of a clock that is dropped and of a clock in orbit.
    - A clock held still at an event horizon would not tick at all.

!!! question "Explanatory notes"
    If you would like a refresher on any of the ideas on this page, these notes go over them.

    - [Special Relativity](../../explanatory-notes/special-relativity.md): why a moving clock runs slow, and how speeds add.
    - [Clocks and Coordinates](../../explanatory-notes/clocks-and-coordinates.md): whose clocks set the time, and what does not depend on the choice.

Time dilation in flowing space comes down to one rule: a clock runs slow by special relativity's factor for its speed
*through the space it is in*,

$$
\frac{d\tau}{dt} = \sqrt{1 - \frac{w^2}{c^2}}
$$

not for its speed as anyone else sees it. [Seven dials](https://en.wikipedia.org/wiki/Seven_Dials,_London) round a
single body, with space falling into it, show what that means:

<iframe src="../../../viewer/index.html?player&run=../runs/fallingClocks/clocks_bars.full.json" width="100%" height="640" loading="lazy" title="Falling, held and thrown: seven dials round a body with space falling into it"></iframe>

*Falling, held and thrown. One dial on the top edge keeps the time of a clock far away, and six clocks move or are
held round a body with space falling into it. Each clock's dark arrow, w, is its velocity through the space it is in.
Its coloured arrow, v, is its velocity across the picture. Press play to watch.*
[Open full screen](../../../viewer/index.html?run=../runs/fallingClocks/clocks_bars.full.json){ target=_blank }

The rings are space falling into the body. Each dial's hand turns with its own clock's time, and the bars
underneath show the same times side by side. The colours run from green, for a clock that keeps the time of the
clock far away, to red, for the slowest clock that is still running.

| Clock | In the player | What it does | Its rate |
| --- | --- | --- | --- |
| 1 | the dial on the top edge | is at rest far away | 1 |
| 2 | falling | falls with the space, from 50 km to the surface | 1.0000 |
| 3 | surface | is held still on the surface | 0.8096 |
| 4 | rising | is thrown up from the surface at the escape speed | 0.7088 |
| 5 | dropped | is let go from rest, 28 km from the centre | 0.9591 |
| 6 | orbiting | goes over the body on a circle, 31 km from its centre | 0.8937 |
| 7 | horizon | is held still where an event horizon would be | 0 |

A clock's rate here is its own time over the run, divided by clock 1's. Each rate agrees with general relativity to
six figures.

The body in the player is not a real planet. It has 1.4 times the mass of the Sun, and its surface is only 12 km from
its centre, which makes it as dense as a neutron star. That is so the clocks differ by enough to see. Round the Earth,
clocks 1 to 6 differ by no more than three parts in a thousand million.

## Clock 1: far away, at rest

Far from the body, space is at rest, and so is clock 1. It moves through no space, and its time is the base time the
others are compared with: the time $t$ in the rule above, which these pages call the flow's time. In the player it
is the dial on the top edge, and it is called the global time there.

Of course, we could have chosen an observer moving at any speed. There is no preferred frame of reference, and
special relativity works the same for all of them. We choose one at rest relative to the body because it makes the
flow, and everything else, simplest to describe.

## Clock 2: falling in from far away

Clock 2 was let go from rest far away, and has been falling ever since. But space is falling too, at exactly the
speed a clock falling from rest far away has: the escape speed, $u = \sqrt{2GM/r}$. So clock 2 moves *with* its space.
Relative to the space around it, it isn't moving at all, $w = 0$, and it has no time dilation. However fast it falls,
and however deep it gets, it keeps the same time as clock 1.

In the player this is the clock named falling. The player picks it up 50 km from the centre, already falling at the
escape speed. It stays on one ring of falling space all the way down, it has no w arrow, and its bar keeps pace with
clock 1's.

## Clock 3: held still on the surface

Clock 3 sits on the body's surface, at rest as far as anyone on the surface can tell. But space is falling past it
at $u$, so relative to its space it is moving *upward* at $u$, and by the rule it runs slow:

$$
\sqrt{1 - \frac{u^2}{c^2}} = \sqrt{1 - \frac{2GM}{rc^2}}
$$

which is exactly general relativity's time dilation for a clock held still at $r$ (see the
[Hypothesis](../hypothesis.md)). On the Earth's surface, $u$ is 11.2 km/s, and clock 3 loses 60 microseconds a day
against clock 1.

In the player this is the clock named surface. Space falls past it at 0.59 of the speed of light, so its w arrow
points straight up (relative to the planet), and it runs at 0.81 of clock 1's rate.

## Clock 4: escaping

Clock 4 has been thrown straight up from the surface at the escape speed. Relative to the ground it moves up at $u$,
but the ground is itself moving up through space at $u$. The two speeds add relativistically, so clock 4 moves up
through its space at

$$
w = \frac{u + u}{1 + u^2/c^2}
$$

and runs slower still. When $u$ is far below the speed of light, this is very nearly $2u$. On the Earth it is, and
clock 4 starts out losing 240 microseconds a day, four times as much as clock 3, since the dilation goes as the speed
squared. As it climbs it slows down, the space around it falls more slowly, and its
speed through space falls away. Far out it comes to rest, in space that is at rest, and runs at clock 1's rate again.

In the player this is the clock named rising. There $u$ at the surface is 0.59 of the speed of light, which is too
fast for the sum to be near $2u$, and the clock leaves the surface moving through its space at 0.87 of the speed of
light. Its w arrow shrinks as it climbs, and over the run it keeps 0.71 of clock 1's time.

## Clock 5: falling from a near point

Clock 2 has no time dilation, but that doesn't mean every falling clock is free of it. Clock 5 is dropped from rest,
part of the way up. Until the moment it is let go it is like clock 3, held still and moving up through its space at
the speed of the space falling past it. Letting go doesn't change that. It starts its fall still moving up through
its space, and although it then speeds up, it never quite catches the space falling around it.

In the player this is the clock named dropped. Its w arrow points up, and it shrinks as the clock falls but never
disappears. The clock reaches the surface at the same moment as clock 2, having kept 0.96 of clock 2's time.

A falling clock's time dilation depends on where it was let go: the higher it started, the less it has. Only a clock
that started from rest far away, where space is at rest too, falls with no dilation at all.

## Clock 6: in orbit

The single rule for time dilation works for any body, whether it is stationary, following a ballistic path or an
orbit, or on any other trajectory. Instead of treating the time dilation of special relativity and the time dilation
of gravity separately, we only have to worry about one: the time dilation relative to the local space.

Clock 6 is on a circular orbit, and in the player it crosses over the body from left to right. It moves sideways at
the orbital speed, $\sqrt{GM/r}$, while space falls straight down past it at $u = \sqrt{2GM/r}$. Its velocity
through its space is therefore partly sideways and partly up. The two parts are at right angles, so their squares
add:

$$
w^2 = \frac{GM}{r} + \frac{2GM}{r} = \frac{3GM}{r}
$$

and the clock runs at $\sqrt{1 - 3GM/rc^2}$ of clock 1's rate. This is general relativity's result for a clock on a
circular orbit. In the player this is the clock named orbiting. Its w arrow points up and forward, and it runs at
0.89 of clock 1's rate.

## Clock 7: at the event horizon

The last dial sits where the body's event horizon would be. The planet in the player has no horizon. A horizon forms
only when a body is squeezed inside the distance at which space falls in at the speed of light, which for this body
is 4.1 km from the centre, the dotted circle in the player. The dial is drawn there, with space falling past it as it
would into a [black hole](../black-holes.md) of the same mass, to show where the rule leads.

A clock held still at a horizon would have to move up through its space at the speed of light, $w = c$, and the rule
gives its rate as

$$
\sqrt{1 - \frac{c^2}{c^2}} = 0
$$

It would not tick at all. No clock can move through space at the speed of light, so no clock can be held there. The
dial shows the limit of a clock held closer and closer to a horizon: its hand never moves, and its bar stays empty.

Clock 2 is different. A clock like it falls through a horizon with the space, at rest in that space, and still
keeping clock 1's time.

## Clocks far apart

Comparing clocks that are far apart depends on how the distant ones are set, which is a choice: these pages use the
flow's time, the time clocks 1 and 2 keep. When two clocks meet, their readings can be compared directly, and those
comparisons are the same in flowing space as in general relativity: a clock carried up a tower and back down again
comes back with the same reading in both. The [Black Holes](../black-holes.md) page uses
signals sent between distant clocks to make the same point close to a black hole.

!!! question "Explanatory note: special relativity still applies locally"
    The rates on this page are all measured against one time, the time that clock 1 keeps. From that global point of
    view, clock 2 runs faster than clocks 3 and 5.

    Close up, the rules of special relativity still apply. As two clocks pass each other, each one can take itself to
    be at rest and the other to be moving, and each sees the other clock running slow. When clock 2 reaches the
    surface it passes clock 3 at 0.59 of the speed of light. To clock 2, clock 3 is running at 0.81 of its own rate.
    To clock 3, it is clock 2 that is running at 0.81 of its own rate.

    The two views do not contradict each other. Two passing clocks can compare their readings directly only at the
    moment they meet. To say which one is running slow, each has to judge what the other reads when it is some way
    off, and the two do not agree about which moments far apart are the same moment. The rates on this page come
    from one choice of those moments, the flow's time.

    - [Special Relativity](../../explanatory-notes/special-relativity.md#moving-clocks-run-slow): why each of two passing clocks sees the other run slow, and why that is not a contradiction.

!!! example "Going further"
    - [How Much Gravity Can Go in the Clocks?](../../rabbit-holes/clocks.md): a family of models that share gravity between the flow and the clocks.
    - [Clocks](../../tools/viewers/clocks.md): the viewer's clock displays, which the player on this page uses.

*The code: studies/falling_clocks.py (the six clocks in the player, each checked against exact general relativity).*
