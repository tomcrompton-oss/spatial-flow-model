# Reading This Document

This page is for the reader who wants to follow how the model was built. If you only want to use the simulations,
[Using the Players and the Simulator](players.md) is the page for you.

## How the document is built

The model was built one step at a time, and the document follows the same order. Each page does the same three
things.

1. It starts with **a test the last model fails**: a measurement, or a prediction of general relativity.
2. It makes **one change** to the model.
3. It runs the tests again, and says **where the new model stops**.

Each Part ends with a scorecard: every model in that Part against every test. So the document can be read at three
depths. The Key points box at the top of each page gives its result. The scorecards give a Part's result. The pages
give the reasons.

## The six Parts

| Part | The question | What it ends with |
| --- | --- | --- |
| [1. One body](../part1/hypothesis.md) | Does flowing space give gravity round a single body? | Yes, exactly: the four classic tests, black holes and spinning holes |
| [2. Several bodies at rest](../part2/two-body-problem.md) | How do two bodies' flows combine? | A flow with no swirl, with space stretched across it |
| [3. Moving bodies on given paths](../part3/dynamic-models.md) | What flow does a moving body carry? | One potential for all the bodies, with small corrections |
| [4. Bodies moving each other](../part4/bodies-moved-by-the-flow.md) | How does a body move in a flow that includes its own? | Each body moves with the space round it; spin comes for free |
| [5. Gravitational waves](../part5/index.md) | Can flowing space carry waves, and lose energy to them? | Yes, with the energy loss taken from general relativity |
| [6. Hawking and Unruh radiation](../part6/index.md) | What does the picture say about a horizon's glow? | Where the temperature comes from |

The [Conclusion](../conclusion/index.md) gathers the results into one scorecard, lists the model step by step, and says
what is still open.

## What you need to know

School physics is enough for most pages: speed, acceleration, Newton's law of gravity, and the idea from special
relativity that a moving clock runs slow. A few pages use vector calculus. Each of those opens with a Reader's note
that says what can be skipped.

!!! question "Explanatory notes"
    If any of that is rusty, [Appendix D, the Explanatory Notes](../appendix-d/index.md) goes over it for a reader who
    is new to it: Newton's gravity, special and general relativity, what "to the first order" means, and more.

Symbols and terms are explained where they first appear, and hovering over one on any page shows its meaning.
[Symbols and Terms](../appendix-a/symbols.md) lists them all.

## The boxes

Four kinds of box appear throughout.

!!! note "Reader's note"
    How to read the page: what it needs, and whether it can be skipped.

!!! abstract "Key points"
    The page's result, in at most three sentences. Reading only these boxes gives the whole story.

!!! question "Explanatory notes"
    Background for a reader new to the physics a page uses, in [Appendix D](../appendix-d/index.md).

!!! example "Going further"
    Where to look next: the Rabbit Holes, the simulations behind the page, and outside reading.

## Reading the scorecards

- ✅ means the model was run on the test and agrees with general relativity, or with the measurement, to the
  accuracy shown.
- ❌ means it was run and fails, with the size of the miss.
- **not run** means exactly that. A blank is never used to mean a pass.
- **argued** means the result follows from equations the model is shown to obey, but no simulation ran that test.

## How models are numbered

A model that was kept has a number, such as 2.1: the Part that introduced it, then its place in that Part. A model
that was tried and dropped has a letter, such as 2.A. [The Model, Step by Step](../conclusion/step-by-step.md) lists the
kept ones, and [The Discarded Models](../appendix-b/discarded-models.md) lists the rest.

## Leaving a comment

Every page ends with a Comments section, where you can ask a question or point out a mistake. The comments are kept
as discussions in the site's [GitHub repository](https://github.com/tomcrompton-oss/spatial-flow-model/discussions),
so writing one needs a GitHub account. Reading them does not.

## What can be skipped

- [White Holes](../part1/white-holes.md), which is an aside.
- [Deriving Curved Space](../part2/deriving-curved-space.md), which is the mathematics behind a result stated elsewhere.
- Everything in [Appendix B, the Rabbit Holes](../appendix-b/index.md): the models that failed and the side questions.
