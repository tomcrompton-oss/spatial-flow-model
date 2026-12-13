# Reading This Document

This page is for the reader who wants to follow how the model was built. If you only want to use the simulations,
[Using the Players and the Simulator](players.md) is the page for you.

## How the document is built

The model was built one step at a time, and the document follows the same order. Most pages follow the same
pattern.

1. It starts with **a test the last model fails**: a measurement, or a prediction of general relativity.
2. It makes **one change** to the model.
3. It runs the tests again, and says **where the new model stops**.

Each Part ends with a scorecard: every model in that Part against every test. So the document can be read at three
depths. The Key points box at the top of each page gives its result. The scorecards give a Part's result. The pages
give the reasons.

## The seven Parts (and an Interlude)

| Part | The question | What it ends with |
| --- | --- | --- |
| [1. One body](../part1/hypothesis.md) | Does flowing space give gravity round a single body? | Yes, exactly: the four classical tests, black holes and spinning holes |
| [2. Several bodies at rest](../part2/two-body-problem.md) | How do two bodies' flows combine? | A flow with no swirl, with space stretched across it |
| *[Interlude. Seams](../seams/index.md)* | *What is the seam where two bodies' flows meet?* | *A feature of how the clocks are set, which no measurement could find* |
| [3. Moving bodies on given paths](../part3/dynamic-models.md) | What flow does a moving body carry? | One potential for all the bodies, with small corrections |
| [4. Bodies moving each other](../part4/bodies-moved-by-the-flow.md) | How does a body move in a flow that includes its own? | Each body moves with the space round it; spin comes for free |
| [5. Gravitational waves](../part5/index.md) | Can flowing space carry waves, and lose energy to them? | Yes. The waves are carried as a field, and their pull on the bodies is read from it |
| [6. Hawking and Unruh radiation](../part6/index.md) | What does the picture say about a horizon's glow? | Where the temperature comes from |
| [7. The expanding universe](../part7/index.md) | What does the model's one rule say about dark energy? | The expanding universe with dark energy, exactly, with the density put in by hand |

The [Conclusion](../conclusion/index.md) gathers the results into one scorecard, lists the model step by step, and says
what is still open.

## What can be skipped

You can stop at any point. There are four natural places to stop.

- **After Part 1.** This gives you the best conceptual model, which works perfectly in the simplest case, a single
  body.
- **After the Interlude.** This takes you to the point where the model is no longer quite so intuitive, or so
  representative of physical processes.
- **After Part 4.** This gives you a functioning model of most astronomical situations.
- **After the Conclusion.** This is the end of the main document. If you make it that far, several of the
  [Rabbit Holes](../rabbit-holes/index.md) are worth reading, especially
  [Two Flows at Once](../rabbit-holes/superposition.md).

Pages that do not contribute directly to the main journey, such as [White Holes](../part1/white-holes.md), are
clearly marked and can be skipped.

## What you need to know

School physics is enough for most pages: speed, acceleration, Newton's law of gravity, and the idea from special
relativity that a moving clock runs slow. Where a page works something out with vector calculus or more advanced
maths, the working is in a derivation box that stays shut unless you open it (see [The boxes](#the-boxes) below).
A few pages are mathematical throughout, and they open with a Reader's note that says what can be skipped. Some knowledge of the concepts of general relativity (time
dilation, curved spacetime) is also useful.

The document starts slowly and gets harder, by necessity, as it goes on.

!!! question "Explanatory notes"
    If any of that is rusty, [Appendix B, the Explanatory Notes](../explanatory-notes/index.md) goes over it for a reader who
    is new to it: Newton's gravity, special and general relativity, what "to the first order" means, and more.

Some of the Rabbit Holes in [Appendix C](../rabbit-holes/index.md) are more advanced than the main document. More
advanced readers may find the pace of the main document a little slow, but I hope that they will still appreciate
it.

Symbols and terms are explained where they first appear, and hovering over one on any page shows its meaning.
[Symbols and Terms](../tools/symbols.md) lists them all.

## The boxes

Five kinds of box appear throughout.

!!! note "Reader's note"
    How to read the page: what it needs, and whether it can be skipped.

!!! abstract "Key points"
    The page's result, in a few sentences or bullet points. Reading only these boxes gives the whole story.

!!! question "Explanatory notes"
    Background for a reader new to the physics a page uses, in [Appendix B](../explanatory-notes/index.md).

!!! example "Going further"
    Where to look next: the Rabbit Holes, the simulations behind the page, and outside reading.

??? derivation "Derivation"
    The working behind a result: the steps that get from one equation to the next. The result itself is always
    stated outside the box, in words and usually as an equation, so the page reads in full with every box shut.

Derivation boxes start shut. Click a box's title to open or shut that one box. A page that has any derivation
boxes also has a **Show Derivations** switch at the top right, under "How to read these pages". Turning it on opens
every derivation box on the page, and it stays on for every page you visit afterwards, until you turn it off. This
page has one derivation box, above, so its switch is there to try. When a page is printed, every box is printed
open.

## Reading the scorecards

- ✅ means the model was run on the test and agrees with general relativity, or with the measurement, to the
  accuracy shown.
- ❌ means it was run and fails, with the size of the miss.
- **not run** means exactly that, normally because the model has already been discounted by other failures.
- **argued** means the result follows from equations the model is shown to obey, but no simulation ran that test.

## How models are numbered

Each model has a number and a name. Two examples show how the numbers work.

- **Model 2.1, Potential flow**, was kept. It gives several bodies one flow with no swirl
  ([Potential Flow](../part2/potential-flow.md)).
- **Model 2.A, Added flows**, was tried and dropped. It added each body's own flow to the others'
  ([Added Flows](../rabbit-holes/added-flows.md)).

The first number is the Part of the document that introduced the model, which is Part 2 for both of these. What
comes after the point says whether the model was kept. A number means that it was kept, and the numbers run in
order, so 2.1 is the first model that Part 2 kept. A letter means that it was tried and dropped, and the letters
run in order too, so 2.A is the first model that Part 2 dropped.

[The Model, Step by Step](../conclusion/step-by-step.md) lists the kept ones, and
[The Discarded Models](../rabbit-holes/discarded-models.md) lists the rest.

## Leaving a comment

Every page ends with a Comments section, where you can ask a question or point out a mistake. The comments are kept
as discussions in the site's [GitHub repository](https://github.com/tomcrompton-oss/spatial-flow-model/discussions),
so writing one needs a GitHub account. Reading them does not.
