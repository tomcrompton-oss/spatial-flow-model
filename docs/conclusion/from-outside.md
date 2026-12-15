# What Comes From Outside

!!! abstract "Key points"
    - Three things have to be put into the model from outside: special relativity, the bodies' masses, and Einstein's equation as one law about falling space.
    - Two more are needed as the model stands: space at rest far from the bodies, and the radiation reaction beyond the leading order.
    - Everything else follows from the flow and those five.
    - Term by term, two bodies at the first order beyond Newton feel only each other's own fields. Einstein's equation reaches them there only through the size of one term.

The [Ship of Theseus](https://en.wikipedia.org/wiki/Ship_of_Theseus) is a well-known question in philosophy: if
every plank of a ship is replaced, one at a time, is it still the same ship? The question also works in reverse.
Suppose I built a ship of my own, and then replaced my mast, my rigging and my deck with the ones from Theseus's
ship. At what point would the ship stop being mine? The same can be asked of this model. How many ideas and
corrections can be brought in from general relativity before the original hypothesis loses what made it its own?

Each step of [the model, step by step](step-by-step.md) brings something in from outside the flow: Newton's law,
special relativity, Einstein's equations, the post-Newtonian metric, Hadamard's averaging. This page asks which of them
can be derived from the flow of space instead.

The answer: most of them, but not all. Three things have to be put in.

1. **Special relativity, locally.** This is the model's premise.
2. **The bodies' masses**, and with them $G$.
3. **A single law about the flow.** It is Einstein's equation, in a form that is a statement about falling space.

Two more are needed as the model stands.

<ol start="4">
<li><strong>Space at rest far from the bodies.</strong> This is a condition on the flow.</li>
<li><strong>The radiation reaction beyond the leading order.</strong> At the leading order it is read from the waves the model carries. At the next order the orbit is drained at the rate the waves carry energy away, and the pull at the bodies is not yet built.</li>
</ol>

Everything else follows from the flow and those five.

The third item is Einstein's equation itself. So none of this derives general relativity from the flow without
general relativity's content. In the table below, "Checked" means a study confirms the row with computer algebra,
and "Argued" means the row rests on a short argument that no study tests.

Along the way, some of the original ideas have fallen by the wayside. For example, the hypothesis began with flat
space, but as we looked at more complicated cases, space had to be stretched across the flow. But the core of the
idea has been kept. Space itself moves, that movement is gravity, and a clock is slowed only by its speed through
the space it is in.

!!! note "Reader's note"
    This page is background. It puts the model in context, and nothing else on the site depends on it. It is also the hardest page on the site. The opening above, the section on the ball law and "What is left" give the answer in words. The checks use the notation of general relativity's equations, and are in boxes that stay shut unless you open them. The tables of steps and of terms use some of that notation too.

## The ball law

Baez and Bunn ("The meaning of Einstein's equation", *American Journal of Physics* 73, 644, 2005) put Einstein's
equation as a statement about small balls of freely falling particles. A ball of test particles, at rest relative to
some observer, starts to shrink at a rate set by the energy and pressure inside it:

$$
\frac{\ddot V}{V}\Big|_{t=0} = -4\pi G\,(\rho + p_x + p_y + p_z)
$$

in that observer's frame, for a small ball and at the instant it starts. For one observer this is one equation
(Raychaudhuri's). Holding it for every observer, moving at every speed, is all of Einstein's equation.

"The ball law" is this site's short name for Baez and Bunn's form, not a term in general use: it isn't a law beside
Einstein's but his equation, stated another way.

In the flow picture the law is natural, because free fall is moving with space. A ball carried along with the flow is
a small piece of the flowing space itself, so the law says how falling space converges. A ball moving through the flow
is a cloud of particles crossing it, as light does.

The law isn't "space is conserved". Round one body the flow converges even where there is no mass, since
$\nabla\cdot\mathbf u \propto -r^{-3/2}$. Conserved space would need a flow falling off as $1/r^2$, and that is a
different gravity. The law sets how fast the convergence itself changes, which is the tide.

## What flat space gets right

A study checks the flow model with flat space exactly, with computer algebra. For balls that fall with the flow,
the flow is the ball law exactly, to every order and not only Newton's. So the flat flow of steps 1.1, 2.1 and 3.2
has no Newton in it: it is the ball law for the observers who move with space. A ball moving through the flow is
different. For one body the flat flow is still exact, but for two bodies it misses, by 13% typically and up to 82%.

??? derivation "The checks, in general relativity's terms"
    `studies/ball_law.py` checks exactly, with computer algebra, the flow model with flat space: clocks keeping the flow's
    time, and $\mathbf u = -\nabla S$ for any $S(t, \mathbf x)$. The observers falling with the flow move along
    $n = \partial_t + \mathbf u\cdot\nabla$.

    | Check | Result |
    | --- | --- |
    | $R_{nn}$, the ball law for balls falling with the flow | exactly $-\nabla\cdot(D\mathbf u/Dt)$: minus the divergence of the flow's acceleration |
    | $R_{ni}$, its mixed part (the momentum constraint) | exactly 0 |
    | $G_{nn}$, the Hamiltonian constraint | exactly $\tfrac12(K^2 - K_{ij}K_{ij})$, $K_{ij} = -\partial_i\partial_j S$ |
    | one body, $S = 2\sqrt{2GMr}$ | every component of $R_{\mu\nu}$ is 0 (to 3 × 10⁻¹⁷³ of $GM/r^3$ at three points) |

    With Bernoulli's equation, $|\mathbf u|^2/2 - \partial_t S = \Phi$, the flow's acceleration is $\nabla\Phi$, so
    $R_{nn} = -\nabla^2\Phi = 4\pi G\rho$. That is the ball law for balls falling with the flow, to every order, not only
    Newton's. So the flat flow of steps 1.1, 2.1 and 3.2 has no Newton in it: it is the ball law, exactly, for the
    observers who move with space.

    A ball moving through the flow at velocity $\mathbf w$ sees $R_{nn} + 2w^iR_{ni} + w^iw^jR_{ij}$. With flat space the
    first two terms are already right, so only $w^iw^jR_{ij}$ can be wrong. For one body it isn't:
    Gullstrand–Painlevé is exact Schwarzschild. For two bodies it is: the Hamiltonian constraint fails for the potential
    flow with flat space by 13% typically and up to 82% (`studies/constraints.py`).

This explains the pattern of [Part 2's scorecard](../part2/conclusion.md#the-scorecard). The potential flow with
flat space, model 2.1, passes every Newtonian test and fails at the next order:

- the error a moving ball sees is of order $w^2/c^2$, which is the first order beyond Newton for bodies;
- light is the fastest ball, $w = c$, so it sees the error at full strength. That is why light past Jupiter failed by
  410 microarcseconds while every Newtonian test passed.

Curving space (step 2.2) is what the ball law needs for balls moving through the flow. With it the constraint holds
to within 9 parts in 10¹⁰. It isn't a fix brought in from elsewhere.

The scorecard has one failure left after that. With space curved, a fast mass passing two bodies still ends 9 km
from general relativity's path. [The Flow Corrected](../part2/corrected-flow.md) finds the cause: round two bodies,
model 2.2's clocks moving with space do not quite keep the time at the first order beyond Newton. Step 2.3 adds a
correction of a few parts in 100,000 to the flow, which puts that right, and the fast mass then passes. In the ball
law's terms, the correction belongs to the balls that fall with the flow, at the first order beyond Newton. That
last statement is argued and not checked, as the table below says.

## Step by step

| Step | Brought in as | Can it come from the flow? |
| --- | --- | --- |
| 1.1: the flow's speed is the escape speed | Newton | **Yes. Checked** (`studies/ball_law.py`). It is the ball law for balls falling with the flow, with space at rest far away. Exact (above). |
| 1.2: motion through the flow is special relativity | special relativity | **No.** This is the premise: the equivalence principle, the local physics the flow picture assumes. |
| 1.2: clocks slowed only by their speed through space | the picture | **Yes. Argued.** If space's own observers fall freely, their acceleration, the slope of the clocks' rate, is zero, so the rate is the same everywhere and can be set to 1. It is the premise "moving with the flow is free fall". |
| 2.1: no swirl | Newton's $g$ | **Yes, at Newton's order. Argued.** Free fall keeps swirl at zero if it starts at zero (Kelvin's theorem), so space at rest far away stays free of it. Beyond Newton's order that is no longer true: moving and spinning matter give the flow a small swirl (steps 3.3 and 4.2). Einstein's momentum constraint then limits it. In empty flat space the swirl must have no curl of its own. |
| 2.1: the seams between the bodies' regions, and the rule for crossing them | a choice | **Nothing to derive.** A seam is where the model hands over from the clocks falling towards one body to the clocks falling towards another. That is a choice of how time is kept, and it leaves the spacetime as it is. The crossing rule is what the change of clocks does to a moving thing's momentum ([What a Seam Means](../seams/meaning.md)). |
| 2.2: curved space | Einstein's Hamiltonian constraint | **Partly checked.** Curved space is what the ball law needs for balls moving through the flow: the $w^iw^jR_{ij}$ that flat space gets wrong. The model's curved space was taken from general relativity's metric. It was not solved for from the ball law. One part of the law, the Hamiltonian constraint, is checked (`studies/constraints.py`). The other parts are not. |
| 2.3: the flow's correction, which keeps clocks moving with space on time | general relativity's first post-Newtonian metric for bodies at rest | **Partly checked.** Given that metric, the correction follows from the premise alone: it is what makes a clock moving with space keep the time ([The Flow Corrected](../part2/corrected-flow.md#the-correction)). The metric was taken from general relativity. It has two terms at this order in its clocks' rate, the square of the potential and the term $\psi$. A study checks that the first is what the ball law asks for between the bodies, and that the second comes from each body's own field (`studies/field_from_bodies.py`, below). No study solves the ball law for the correction itself. It is the second of step 3.3's corrections, for bodies at rest. |
| 3.1: a moving body carries its space | a change of frame | **Yes. Argued.** A body moving steadily is a body at rest seen from a moving frame. |
| 3.2: Bernoulli's equation with no constant | Hamilton–Jacobi | **Yes. Checked** (`studies/ball_law.py`). It is the first integral of free fall for a flow with no swirl, and no constant is space at rest far away. $\Phi$ isn't an input: it is the flow's head, and its Poisson equation is the ball law. |
| 3.3: the corrections that keep clocks slowed only by their speed | general relativity's first post-Newtonian metric | **Argued, not derived.** They are the ball law for balls falling with the flow, at the first order beyond Newton (Raychaudhuri's equation). In the code they were taken from general relativity's first post-Newtonian metric. No study solves the ball law for them. |
| 3.3: the corrections' source, the bodies' kinetic and binding energy | general relativity's potentials | **Yes, from one body's field. Checked** (`studies/field_from_bodies.py`, below). The kinetic part is the body's static field boosted to its velocity; the binding part is its static field set in the others' clocks and rulers. |
| 3.3: each body's potential carried at its velocity | the first post-Newtonian vector potential | **Yes, by special relativity. Checked** (`studies/field_from_bodies.py`, below). It is a body's static field boosted to its velocity: half from its clocks and half from its curved space. It is also the momentum constraint, the ball law's mixed part. |
| 4.1: Hadamard's averaging | post-Newtonian theory | **Argued.** The finite part is the field averaged over a small sphere round the body, so the rule is step 1.1's for a body with size: it moves with the space it is in, averaged over the space round it. That a spherical body's structure drops out at this order is a result of post-Newtonian theory. It is brought in, not derived here. |
| 1.3 and 4.2: spin | the river model (Kerr) | **Yes. Argued, and run for one body.** At the first order beyond Newton it is the momentum constraint with the bodies' spin as the source: the same part of the ball law as the moving potentials. Run: the swirl alone, with no twist, gives exact Kerr's frame dragging in the equatorial plane, to the first order in the spin (step 4.2). |
| 5.1: the radiation reaction | the Burke–Thorne potential | **Partly.** The waves themselves come from Einstein's evolution equation for space, the part of the ball law the earlier steps didn't need. In step 5.1 the reaction's potential is taken from general relativity, not derived from the flow. |
| 5.2: the waves carried, and the reaction read from them | space's own evolution equation | **Yes, at the leading order. Checked** (`studies/wave_field_reaction.py`, `studies/wave_field_eccentric.py`). The field the wave equation carries gives Burke and Thorne's potential at the bodies. At the first order beyond Newton the waves are carried too, but the orbit is drained at the rate they carry, as a balance. The pull at the bodies at that order is not built. At the second order the same field, near the bodies, is the part of space the flow lacks (`studies/second_order_field.py`). |
| 5.3: the near zone fed back | general relativity's second-order Hamiltonian | **Yes, for the field's part. Checked** (`studies/second_order_feedback.py`). The field's pull is worked out from its own source, and with it the flow's Hamiltonian becomes general relativity's term by term. The flow's own second-order terms come from the same equations as the first order's (`studies/second_order_flow.py`, for a body in a tide); for two bodies they are argued, not solved. The same part, put into the waves' source, gives general relativity's flux at that order, piece by piece (`studies/second_order_wave_grid.py`, `studies/second_order_odd_moments.py`, `studies/second_order_timing.py`). |

## What is left

- **Special relativity, locally.** The flow picture assumes it; nothing in the flow gives it.
- **The bodies' masses**, and $G$.
- **Space at rest far from the bodies.** Steps 1.1, 2.1 and 3.2 all use it. It is a condition on the flow, put in.
- **The radiation reaction beyond the leading order**, for now. At the leading order it is read from the carried
  waves (step 5.2). At the next order the orbit is drained at the waves' rate, as a balance.
- **The flow's own terms at the second order beyond Newton, for two bodies.** They follow from the same equations as
  the first order's, and are checked for a body in a tide. For two bodies they are argued to be Wilson and Mathews',
  not solved. The part of space that the field's own stress makes is not among the things put in: the field the model
  carries supplies it (step 5.3).
- **The ball law itself**, for what the bodies' own fields don't give: the nonlinearity between them (checked below
  for bodies at rest). At the first order beyond Newton, two bodies feel it only through the size of one term, while
  light, clocks and any third body feel it directly ([below](#a-pair-on-its-own)). It is Einstein's equation, so none
  of this derives general relativity from the flow without general relativity's content. What it shows is that the
  content fits in one sentence about the flow, and that Newton, the post-Newtonian rules and curved space all follow
  from it. The flow describes how space moves; a law about what moves it has to come from somewhere. Jacobson
  ("Thermodynamics of spacetime: the Einstein equation of state", *Physical Review Letters* 75, 1260, 1995) derived
  the law from Raychaudhuri's equation for light rays and the thermodynamics of horizons. That brings thermodynamics
  in from outside instead.

## A body's own field, moving and among others

A second study checks, exactly, where the terms for moving bodies come from. Each can be rebuilt from one body's
field at rest, which is Part 1's one-body flow. A body's field seen from a moving frame gives the moving potentials.
A body's field set in the clocks and rulers of the other bodies' field gives the binding part of the corrections. The
ball law supplies what is left, the part that makes the fields more than their sum.

??? derivation "The checks, in general relativity's terms"
    `studies/field_from_bodies.py` checks, exactly, where the moving-body terms come from. They are three things in
    general relativity's first post-Newtonian metric in its usual
    [harmonic coordinates](../explanatory-notes/harmonic-coordinates.md): the curved space
    $(1 + 2U)\,\delta$ (here $U$ is the potential $\Phi$, written as the literature on general relativity writes it), the vector potential $g_{0i} = -4U_i$, and the potential $\psi$ in the clocks' rate, with the
    bodies' kinetic and binding energy. Each is rebuilt from one body's static field, which is Part 1's one-body flow in
    these coordinates.

    | Built from one body's static field | Against general relativity's first post-Newtonian metric | Result |
    | --- | --- | --- |
    | **Boosted** to a velocity $v$ (special relativity) | one body moving at $v$ | exactly equal, every component |
    | **Set in another body's clocks and rulers** | two bodies at rest, near body 2 | exactly equal. The term in both bodies' masses is −6: −4 from $-2U^2$, −2 from the binding energy |
    | **Between the bodies:** the vacuum ball law for observers at rest, with step 2.2's space | two bodies at rest, away from them: $g_{00} = -(1 - 2U + 2U^2 - 2\psi)$ | met exactly. With $-U^2$ or $-3U^2$ in place of $-2U^2$ it isn't (0.28 off) |

    So:

    - **The moving potentials are a moving body's field.** $4\mathbf U_j$ is what boosting a body's static field puts
      into $g_{0i}$: $2U$ from its clocks and $2U$ from its curved space. Boosted with flat space, as Gullstrand–Painlevé's,
      it gets only the clocks' half.
    - **The corrections' source comes from the bodies' own fields.** Its kinetic part is the same boost. Its binding part
      is a body's field set in the clocks and rulers of the others' field where the body is: its clocks slowed by its
      speed through the others' flowing space, Part 1's clock rule, and its rulers stretched by step 2.2's space.
    - **The ball law supplies the rest:** what makes the fields more than their sum, the $-2U^2$ in $g_{00}$. For bodies
      at rest, their clock rates multiply.
    - **For bodies at rest, these are the terms behind step 2.3.** Its correction is worked out from two terms in the
      clocks' rate, which [The Flow Corrected](../part2/corrected-flow.md#the-correction) writes as $2\Phi^2$ and
      $\psi$. The first is the $-2U^2$ here, and the second is the binding part of $\psi$.

## Term by term

General relativity's first order beyond Newton is usually written as a short list of terms, its first
post-Newtonian metric. The table takes them one at a time and says where each comes from in the model. Besides the
bodies' masses, four sources are enough:

- **The flow.** It is one body's field, exactly.
- **Special relativity.** It gives that field for a body that moves.
- **The clocks and rulers of another body's field.** Near a body, its own field is the field it would have alone,
  measured with the clocks and rulers of the place where it is. This is the equivalence principle, which is part of
  the model's premise.
- **The ball law.** It says how the fields of separate bodies combine in the space between them, and how a body's
  pull spreads out from it.

The first three are the flow and its premise. The fourth is Einstein's equation, put in from outside. The table names
each term as general relativity writes it, in the coordinates of the checks above, its usual
[harmonic coordinates](../explanatory-notes/harmonic-coordinates.md).

| Term | What it does | Where it comes from | Checked or argued |
| --- | --- | --- | --- |
| $2U$ in the clocks' rate, $g_{00}$ | Newton's pull, and clocks running slow lower down | The flow: space falls at the escape speed, and a clock is slowed by its speed through it | Checked, exactly: it is the ball law for balls falling with the flow ([above](#what-flat-space-gets-right)) |
| One body's own $-2U^2$ in $g_{00}$, and its $2U$ in space, $g_{ij}$ | Mercury's extra turn, the bending of light and light's delay | The flow: round one body it is exactly general relativity's spacetime | Checked, exactly ([above](#what-flat-space-gets-right)) |
| The kinetic part of $\psi$, $\tfrac32 v^2$, and the part of $\tfrac12\partial_t^2\sum mr$ that depends on the bodies' velocities | A moving body pulls a little harder | Special relativity: the body's field at rest, seen from a frame in which it moves | Checked, exactly (check A) |
| The moving potentials, $g_{0i} = -4U_i$ | Without them the Moon keeps only a fifth of its de Sitter turn, and an equal-mass binary's orbit turns a third as fast | Special relativity: the same field, half from its clocks and half from its curved space | Checked, exactly (check A) |
| The part of $U_i$ that a spinning body makes | The dragging of frames round the body | Special relativity again, for each piece of a body going round: it gives the flow a swirl | Argued, and run for one body (step 4.2) |
| The binding part of $\psi$, $-U_{\rm others}$ | A body deep in another's potential pulls a little less | The body's field set in the clocks and rulers of the others' field, once the ball law has fixed $-2U^2$ | Checked, exactly (checks B and C) |
| The part of $\tfrac12\partial_t^2\sum mr$ that depends on the bodies' accelerations | For a pair, nothing. With three or more bodies, a small part of the pull of a body that is speeding up | The ball law. The whole of $\tfrac12\partial_t^2\sum mr$ is the delay in a body's pull, which spreads out at the speed of light. For a body moving steadily the delay gives check A's boosted field, and this part is what it adds when the body speeds up. The model takes it from general relativity, with the rest of $\psi$. General relativity's standard post-Newtonian coordinates keep time differently, and there it is in the moving potentials instead ([Will, 2018](../references/references.md#general-relativity-beyond-newton-the-references-the-models-are-checked-against)) | Checked for a pair (check D, below). Not checked with three bodies |
| $2U$ in space, $g_{ij}$, with more than one body | With it, light past Jupiter, lunar laser ranging and a clock falling through a hollow sphere pass. Model 2.1, with flat space, failed all three | The ball law, put in as step 2.2's curved space. In these coordinates it is only each body's own space added up, but the flow with flat space does not give it for more than one body | Partly checked: the ball law's Hamiltonian constraint is met to 9 parts in 10¹⁰ ([above](#what-flat-space-gets-right)) |
| The products of different bodies' potentials in $-2U^2$ | Between two bodies at rest, their clock rates multiply instead of adding. With the binding term, it is what the fast mass passing two bodies needed (Part 2's last row) | The ball law | Checked, exactly. With $-U^2$ or $-3U^2$ in its place the law is not met (check C) |
| A body's internal energy and pressure | They add to the body's mass | The bodies' masses, which are put in. For a spherical body they fold into its mass at this order, a result of post-Newtonian theory that is brought in | Argued (step 4.1) |

### A pair on its own

The same study's fourth check, D, asks which of these terms two bodies on their own actually feel. Each body moves
with the space round it, averaged over a small sphere (step 4.1). Over that sphere the products of the two bodies'
potentials average to zero, so they do not act on either body. A body of the pair feels only the other's own field:
that field at rest, that field moving and changing as the other body's velocity changes, and the other body's mass
as it is changed by sitting in the first body's potential. With nothing more, each body's acceleration is exactly
that of general relativity's two-body equations. The check puts the bodies at general positions with general
velocities, with nothing lined up.

So at this order Einstein's equation reaches a pair of bodies in only one place: the size of the binding term. Near
each body the clocks and rulers fix the binding and the products together, and the ball law says how they are
shared (checks B and C). Anything else in the space between the bodies feels the ball law directly. Light feels the
curved space, and a clock or a third body feels the products as well. Those are the tests that Part 2's models
failed before space was curved and the flow corrected: light past Jupiter, lunar laser ranging, the clock through
the hollow sphere and the fast mass passing two bodies ([Part 2's scorecard](../part2/conclusion.md#the-scorecard)).

One order further this changes. At the second order beyond Newton the field in the space between two bodies does
act on them, through a new part of space that the field's own stress makes. [Part 5](../part5/index.md#the-second-order)
finds that space built from the flow alone lacks this part, and that the field the model carries for the waves
supplies it.

??? derivation "Check D, in general relativity's terms"
    `studies/field_from_bodies.py` (part D) moves each body as a geodesic of the metric of the checks above, with the
    body's own infinite terms removed, as [Moving With Its Own Space](../part4/moving-with-its-own-space.md) does for
    a circular binary. It works out the acceleration of a test body moving with the body, at points on a small sphere
    round it, and keeps the part that does not depend on the sphere's size, averaged over the sphere. This is
    Hadamard's finite part. The two bodies are put at general positions with general velocities in three dimensions,
    with nothing lined up, and the second body has $\tfrac32$ and then $\tfrac13$ of the first's mass.

    Four parts of the metric are each multiplied by a factor. The acceleration is linear in each factor, so one pass
    gives what each part adds. Along the line from body 2 to body 1, in units of $G^2m_1m_2/(c^2r^3)$:

    | Part of the metric | What it adds to body 1's acceleration |
    | --- | --- |
    | The products of the two potentials in $-2U^2$ | 0 |
    | The binding part of $\psi$ | 1 |
    | The bodies' accelerations, in the rate at which $4U_i$ changes | 4 |
    | The bodies' accelerations, in $\psi$'s $\tfrac12\partial_t^2\sum mr$ | 0 |

    None of them adds anything across the line, and the figures are the same for both masses. With all four kept,
    body 1's acceleration is the Einstein–Infeld–Hoffmann acceleration exactly. That acceleration's term along the
    line, $5\,G^2m_1m_2/(c^2r^3)$, is 4 from body 2's moving potential changing as body 2 accelerates, and 1 from the
    binding. With all four left out, everything else in that acceleration is still there exactly. It comes from each
    body's field alone, at rest and moving at its present velocity, and body 1's own field drops out at body 1.

    The products drop out for a simple reason. Near body 1, a product of its potential with a field that is smooth
    there has a part on the sphere that does not depend on the sphere's size. That part, and the same part of the
    product's slope, changes sign between opposite points of the sphere, so its average is zero. The accelerations in
    $\psi$ drop out because each body's acceleration lies along the line between the two. With a third body they
    would not. `studies/binary_regularized.py` found the same for a circular binary. In Part 4's terms, the other
    body's field alone gives $A = -3 + 3\nu$, and with the binding term added it gives general relativity's
    $A = -3 + \nu$.

## Run it

```bash
python3 studies/ball_law.py
```

```bash
python3 studies/field_from_bodies.py
```

```bash
python3 studies/constraints.py
```

*The code: studies/ball_law.py (the ball law with flat space), studies/constraints.py (Einstein's constraint, with
flat space and with curved space), studies/field_from_bodies.py (a body's own field, moving and among others, and what
a pair of bodies feels), studies/lapse_two_bodies.py (light past Jupiter), studies/corrected_flow.py (the fast mass
passing two bodies), studies/lapse_moon.py (the Moon without the moving potentials), studies/binary_regularized.py (a
circular binary, and its turning without the moving potentials).*

!!! example "Going further"
    - [References: where the model's rules come from](../references/references.md#where-the-models-rules-come-from): the sources for each rule.
