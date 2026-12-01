# Checking a Simulation

!!! abstract "Key points"
    - Most paths in gravity have no formula, so they are worked out by computer in many small steps.
    - Every step is slightly wrong, and the errors add up. A number from a simulation is only as good as the check that its step was small enough.
    - The main check is to run it again with the step halved. If the answer hardly changes, it has *converged*.
    - Quantities that ought to stay the same, and cases with a known exact answer, give two more checks.
    - Every figure on the site that comes from a simulation has been through these checks, and each run records its step and its method.

## Why simulate

For one planet round one star, Newton's gravity gives a formula for the whole orbit. Add a third body, or
relativity, or light passing two stars, and in almost every case no formula exists. The path has to be worked out
numerically.

The idea is simple. At any moment, the physics gives the *rates*: how fast the thing's position is changing, and
how fast its velocity is changing. So the computer takes the thing's state now, uses the rates to move it forward
a short time, and repeats. Each repeat is a *step*, and a run may take millions of them.

## Every step is slightly wrong

The rates change during a step, and the step uses rates from particular moments within it. So each step lands
slightly off, and the next step starts from there.

- **Smaller steps are more accurate.** The rates have less time to change.
- **Smaller steps cost more.** Halving the step doubles the number of steps, and the time the run takes.
- **A better method does more with each step.** The simplest method uses the rates at the start of the step. The
  site's method first takes half a step to find the rates in the middle, then uses those for the whole step. This
  *midpoint* step costs twice as much work and is far more accurate ([The Simulator](../appendix-a/simulator.md)).

How fast the error shrinks as the step is made smaller is called the *order* of the method
([Orders of Approximation](orders.md#two-other-uses-of-the-word)).

![A graph of a simulation's error against its step, at the full step, half, a quarter and an eighth. For a first-order step the error halves each time. For a second-order step it falls to a quarter each time, and is much smaller by the eighth](images/convergence.svg)

*How the error shrinks as the step is halved. A first-order step's error halves each time, and a second-order step's falls to a quarter.*

## The main check: halve the step

Nobody knows the exact answer in advance, so the error cannot be measured directly. What can be done is to run the
same case twice, the second time with every step half as long, and compare.

- **If the two answers agree** to the digits that are going to be quoted, the answer has *converged*: the step is
  small enough that it no longer matters.
- **If they differ**, the step is still affecting the answer, and the difference shows by how much.

Two results from [Where a Seam Can Be](../seams/where.md#a-body-in-the-other-bodys-flow) show both outcomes, and
how they are read.

| What was measured | At the step | At half the step | What that says |
| --- | --- | --- | --- |
| How far light in the model strays from general relativity's path | 1,043 m | 1,047 m | Converged. The 1,040 m belongs to the model, not to the step |
| The same, with general relativity written exactly in the flow's time | 7 m | 2 m | Not converged. The few metres are the step's own error, and are shrinking towards nothing |

The second row is as useful as the first. It shows that the two descriptions agree as closely as the arithmetic
can tell, which was the point of the test.

Some runs fail the check, and then no number is quoted. The orbit round a white body and a black body in
[A White Body Beside a Black Body](../seams/white-and-black.md#particles) changes by a large fraction when the step
is halved, and the page says so and gives no figure.

**Estimating the answer at no step at all.** If the method's order is known, two runs can be combined to estimate
what an endlessly small step would give. For a second-order method the error at half the step is a quarter of the
error at the full step, so the true answer lies a third of the difference beyond the finer run. As an illustration
with made-up numbers: if the full step gives 100.4 and half the step gives 100.1, the estimate is 100.0. This is
called Richardson extrapolation.

## A second check: things that should not change

Some quantities ought to stay exactly the same throughout a run, such as the energy of a thing moving round bodies
at rest ([Energy and Momentum](energy-and-momentum.md)). The simulation does not know this. It just takes steps.
So if the energy at the end differs from the energy at the start, that difference came from the steps, and its
size measures their error.

The site's runs record this for each path: where each kept quantity started, where it ended, and how far it
wandered in between. In [Crossing a Seam](../seams/crossing.md#round-and-round) the same idea is turned to another
use. An orbit's energy is tracked step by step to see whether the steps that cross a seam disturb it more than the
others. They do not.

## A third check: cases with a known answer

Where an exact answer exists, the simulation is run on that case first.

- **One body.** General relativity has an exact solution for a single round body, and the model's paths are
  compared with it directly ([The Four Tests](../part1/tests/index.md)).
- **Several bodies.** There is no exact solution, so the comparison is with general relativity to the first order
  beyond Newton, itself run through the same simulator at the same step. Running both the same way means that most
  of the step's error is the same in each and drops out of the difference.

## Other things that can go wrong

- **Close passes.** Near a body everything changes quickly, and a step that is fine far away is too coarse there.
  Some runs shorten the step automatically as a thing nears a body.
- **Rounding.** A computer keeps about sixteen digits of each number. Each step loses a little in the last digit,
  and over millions of steps that adds up. So steps cannot be made endlessly small: below some size, rounding
  makes the answer worse, not better.
- **Subtracting nearly equal numbers.** Most results on the site are small differences between two large
  quantities, such as two paths a million kilometres long that differ by metres. The difference keeps far fewer
  good digits than either path.
- **Settings that do not reach every part of a run.** A long run is split across several processes, and each must
  be given the same settings. The site passes them explicitly for that reason.

## What the site records

Each study's summary states the step and the method used, and many give each number at two steps so that the
change on halving can be seen. Tables in the main text often carry a short note saying how much their figures
change when the step is halved.

If you run a study yourself, the same advice applies: halve the step and run it again
([Running Your Own Simulations](../appendix-a/running-your-own.md)).
