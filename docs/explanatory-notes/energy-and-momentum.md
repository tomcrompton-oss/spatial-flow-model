# Energy and Momentum

!!! abstract "Key points"
    - Energy, momentum and angular momentum are quantities that stay the same while everything else about a moving thing changes.
    - Each one is kept for a reason: energy when nothing changes with time, momentum when nothing changes from place to place, and angular momentum when nothing changes on turning round a centre.
    - Where that reason fails, the quantity is not kept. A thing moving among bodies that are themselves moving does not keep its energy.
    - The site uses these quantities as checks on its simulations, and the rule for crossing a seam is built from them.

## Three things that are kept

**Momentum** is a measure of how hard a moving thing is to stop. At everyday speeds it is the thing's mass times
its velocity, so it has a direction. A thing with no force on it keeps its momentum: it goes on in a straight line
at a steady speed. When two things collide, momentum passes from one to the other, and the total is unchanged.

**Energy** comes in several forms that can be exchanged. Two matter for a thing moving under gravity.

- *Energy of motion*, also called kinetic energy, is $\tfrac12 mv^2$ at everyday speeds.
- *Potential energy* is the energy the thing has because of where it is. In gravity it is the thing's mass times
  the potential ([Newton's Gravity](newtonian-gravity.md)), and it is lower nearer the body.

As a thing falls it loses potential energy and gains the same amount of energy of motion. Their sum stays the
same. A planet on an oval orbit shows this each time round: it moves fastest where it is closest to the Sun and
slowest where it is furthest, and the total never changes.

**Angular momentum** measures motion round a centre. For a small thing it is its mass, times its distance from the
centre, times the part of its velocity that is across the line to the centre. A spinning skater who pulls in their
arms turns faster, because the angular momentum is kept while the distance shrinks. A planet does the same: the
line from the Sun to the planet sweeps out equal areas in equal times, which is Kepler's second law.

## Why they are kept

These are not three separate rules. Each follows from a sameness in the situation, and the mathematician Emmy
Noether showed in 1918 that this is always so.

| If nothing changes when you | then this is kept |
| --- | --- |
| wait: the situation is the same at every time | energy |
| step sideways: the situation is the same at every place along some direction | momentum in that direction |
| turn about a centre: the situation looks the same from every angle | angular momentum about that centre |

This is the most useful thing to know about them, because it says when each one can be relied on.

- **Round a single round body at rest**, nothing changes with time and nothing changes on turning. So a passing
  thing keeps its energy and its angular momentum. It does not keep its momentum, because the situation is not the
  same from place to place: the body is here and not there.
- **Round two bodies at rest**, nothing changes with time, so energy is kept. Turning about either body changes
  the picture, so angular momentum is not kept.
- **Round bodies that move**, the situation changes with time, and a passing thing does not keep even its energy.
  This is how a spacecraft gains speed by swinging past a moving planet.

The total for everything together, bodies and all, is always kept. It is only a single thing moving through a
given arrangement that can gain or lose.

## With relativity

Special relativity changes the formulas and keeps the ideas ([Special Relativity](special-relativity.md)).

- **Light has energy and momentum** though it has no mass. Its energy sets its colour: light that loses energy
  climbing out of gravity is reddened.
- **Mass counts as energy**, by $E = mc^2$.
- **Energy and momentum grow without limit** as a thing nears the speed of light, which is why it cannot reach it.

General relativity adds one more. **Gravitational waves carry energy away.** Two stars in orbit round each other
lose energy to the waves they send out, and their orbit slowly shrinks ([Part 5](../part5/index.md)).

## In flowing space

In the site's model a moving thing has three velocities, and it helps to keep them apart.

- $\mathbf u$ is the velocity of space where the thing is.
- $\mathbf w$ is the thing's velocity *through* space.
- $\mathbf v = \mathbf u + \mathbf w$ is its velocity as a distant observer would map it.

The model's clocks go by $\mathbf w$, the speed through space. The quantity the site
calls the momentum, written $\mathbf p$, is defined so that the sameness rules above hold for it. Because space is
moving, it is not simply the mass times any one of these velocities. The pages that need the difference say so.

## Where the site uses this

- **As a check on every simulation.** A simulation moves things in small steps, and each step is slightly wrong.
  Where a quantity ought to be kept exactly, any change in it measures that error. The site's runs record how far
  each kept quantity has wandered ([Checking a Simulation](checking-a-simulation.md)).
- **In the rule for crossing a seam.** A seam at rest does not change with time, so a thing crossing it keeps its
  energy. Nothing changes along the direction at right angles to the flow's jump, so it keeps that part of its
  momentum. Those two facts fix what happens ([Crossing a Seam](../seams/crossing.md)).
- **In the tests.** The turning of Mercury's orbit and the bending of light are both worked out for a thing that
  keeps its energy and angular momentum round one body ([The Four Tests](../part1/tests/index.md)).
