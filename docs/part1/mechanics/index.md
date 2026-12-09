# Mechanics of Spatial Flow

!!! abstract "Key points"
    - A particle's velocity as seen from far away is the velocity of the space it is in plus its own velocity through that space: $v = u + w$.
    - Things have no inertia against the motion of space itself, so they do not feel space speeding up.

## The basics

A particle has a location and a velocity relative to the region of space it is in.

Think of ants on a sheet of paper: some may be standing still on the paper, some moving. If we move the paper around,
the ants move with it, without it affecting their positions or velocities relative to the paper. An observer at a
distance would see each ant moving at a combination of its own velocity and the paper's.

![Ants on a sheet of paper, first still, then moved: each ant keeps its own velocity w on the paper, the paper moves at u, and from outside each ant is seen moving at v = u + w](images/ants.svg)

*Each ant keeps its own velocity on the paper while the paper is moved. From outside, each ant's velocity is the paper's plus its own.*

Real ants would notice a small jolt when we start or stop moving the paper. But if space itself were accelerated,
its occupants would not be aware of it. Objects have no inertia against the motion of the very space they sit in:
space is not like the tablecloth in the party trick, where a hard enough pull leaves the vase standing on the table.

Conventions:

- $v$ is a particle's velocity, as seen by a distant observer.
- $u$ is the velocity of the space the particle is in.
- $w$ is the particle's velocity relative to that space.

![A particle in a patch of flowing space: the space's velocity u, the particle's velocity w relative to it, and their sum v = u + w, the velocity a distant observer sees](images/vectors.svg)

*The space moves at u, the particle moves through it at w, and a distant observer sees their sum, v.*

The word "flow" brings a river to mind, and any flotsam and jetsam that falls into a river is carried to its
destination. But space is empty. A river quickly speeds a floating object up to its own speed, and still water slows
and stops a moving one; space does not slow moving objects, so we would not expect steadily moving space to speed up
a stationary one.

The [Hypothesis](../hypothesis.md) says *that* space flows. The postulates below say *how* things move in it.

**Postulates**

1. A particle in moving space has a velocity, seen by a distant observer, made up of the velocity of the space it is
   in plus its own velocity relative to that space: $v = u + w$.
2. Objects within a region of space move and accelerate with the space, without any change in their relative
   position or velocity, and without feeling any force.
3. In the [Newtonian](newtonian.md) version of the mechanics, moving between regions of space flowing at different
   rates does not change a particle's velocity $v$. In the [relativistic](special-relativistic.md) one the change
   in $w$ is added relativistically, and crossing between regions does turn $v$ a little.

Postulates 2 and 3 don't contradict each other. A falling particle's $v$ does change, but only because the space it is
in speeds up as it falls, and carries the particle with it (postulate 2). Crossing from one region of space into
another adds nothing to that (postulate 3).

## Approach

Part 1 starts with the simplest case: a single non-rotating, spherically symmetric body, with test particles of
negligible mass moving under no other force (though a particle may be held still, like an object on the surface of a
planet). The mechanics are described first in [Newtonian](newtonian.md) terms, then with
[special relativity](special-relativistic.md). The Newtonian version is run as a simulation on its own page. The
version with special relativity is the flow model itself, and it is run in [The Four Tests](../tests/index.md) and on
the black hole pages that follow them. [The Seven Dials](four-clocks.md) then shows what the special relativistic
version means for time.

## The velocity of space

We assume that space round such a body follows the path of test particles falling from rest far away. Then the space at distance $r$ from the body has a velocity whose size is the
classical escape speed, and it points towards the body (along the unit vector $\hat n$ pointing at it). We call this the
gravitational velocity:

$$
\mathbf u = v_e\,\hat n = \sqrt{\frac{2GM}{r}}\;\hat n
$$

The [Hypothesis](../hypothesis.md) wrote its size as $v_e$. From here on we write the velocity of space as
$\mathbf u$, as in $\mathbf v = \mathbf u + \mathbf w$.

- It is a true velocity, with a direction. The classical escape speed is only a speed.
- It always points directly at the body: round a body that doesn't spin, space only ever flows towards it. Unlike
  water down a drain, it does not spiral round it.
- Its kinetic energy per unit mass is the Newtonian potential: $\tfrac12 u^2 = GM/r = \Phi$. This site takes the
  potential $\Phi$ as positive throughout, larger nearer a body. This is what makes
  the [Newtonian](newtonian.md#why-this-is-newtons-gravity) mechanics come out as Newton's gravity.
