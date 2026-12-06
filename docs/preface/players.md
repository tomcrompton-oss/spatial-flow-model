# Using the Players and the Simulator

Most pages on this site have simulations built into them. This page is a short guide to using them as you read,
and to the simulator that made them.

## A player

A player is a simulation that has already been run, shown in the page. It draws the paths of particles and light,
the bodies, and usually the flow of space behind them.

Here is one: a traveller falling into a black hole.

<iframe src="../../viewer/index.html?player&run=../runs/blackHoles/blackHoles_fall.full.json" width="100%" height="480" loading="lazy" title="Falling into a black hole"></iframe>

*A player. Press play to replay the run.*
[Open full screen](../../viewer/index.html?run=../runs/blackHoles/blackHoles_fall.full.json){ target=_blank }

- **Play** replays the run from the start. A run takes 20 seconds at normal speed.
- **The speed menu** slows the replay down to a tenth of that speed or speeds it up to ten times.
- **The slider** can be dragged to any moment of the run.
- **The full-screen button** opens the same run in the explorer, where everything about it can be changed.

A player stays fitted to its run. It does not pan or zoom. Some players show two views side by side, for example an
orbit on the left and a graph of something measured from it on the right.

## The explorer

**Open full screen**, under each player, opens the run in the explorer. Nothing needs to be installed.

In the explorer you can:

- **Move around.** Drag to pan, scroll to zoom, and double-click to fit the run to the window again.
- **Choose what is drawn.** A panel beside the plot has three tabs. *Results* shows or hides each path. *View* sets
  the axes and the units. *Background* chooses what is drawn behind the paths: arrows for the flow of space, arrows
  for how fast it speeds up, seams, horizons and more.
- **Read off values.** Hovering on a path shows the numbers at that point. The *Measure* tool gives the distance
  between two points.
- **Plot something else.** *Add…* makes a new graph from the results that are open, such as the distance between two
  paths, or how far an orbit's closest point moves each time round.
- **Compare two views.** *Split view*, in the *Layout* menu, puts two views side by side, played on one clock.
- **Share what you see.** *Copy link*, in the *Share* menu, copies a link that reopens the explorer exactly as you left
  it.

Every control has help that appears when the pointer rests on it. [The Viewer](../appendix-a/viewers/index.md) describes all of
them.

## The simulator

The simulator is the code that made every run on this site. It moves particles and light through flowing space one
small step at a time, and writes down where each one went. A player only replays what the simulator wrote.

You can run the simulator yourself. It is written in Python, and the code can be downloaded from the
[repository](https://github.com/tomcrompton-oss/spatial-flow-model).

- **Rerun a study.** A study is a script that sets up an experiment, runs one or more models, and compares them
  with general relativity. There are about eighty, and most finish in seconds or minutes.
- **Use the studio.** The studio is the explorer running on your own computer. It can rerun a study, or set up and
  run a new simulation of a single particle, without any code being written.
- **Write your own.** Anything more than a single particle means editing a short script.

[Running Your Own Simulations](../appendix-a/running-your-own.md) explains each of these, and
[The Simulator](../appendix-a/simulator.md) describes how the code is built.

## Which model to trust

The site builds its model in steps, and many players show a model that was later replaced. That is deliberate: the
failures are part of the story. The caption under each player says which model it shows.

- A model with a **number**, such as 2.1 or 3.2, was kept.
- A model with a **letter**, such as 2.A or 3.B, was tried and dropped.
- **The full model** is all the kept steps together. It agrees with general relativity on every test it was run on.
  [The Model, Step by Step](../conclusion/step-by-step.md) lists what is in it.

## Three things to try

- **Fall into a black hole.** Replay the player above slowly. The traveller (blue) sends a signal at regular
  intervals by its own clock, and each signal (orange) takes longer to climb out than the last.
  [Black Holes](../part1/black-holes.md) explains why.
- **Bend light past the Sun.** [The Bending of Light](../part1/tests/bending.md) has a player of light passing the Sun.
  Open it full screen and zoom in on the Sun to see the bend, which is far too small to see at full scale.
- **Watch two stars spiral together.** [Part 5](../part5/index.md) has a binary losing energy to gravitational waves, beside
  a ring of free particles stretched by the waves it sends out.

## Every run in one place

[Results](../appendix-a/results.md) lists every run published with the site, with a link that opens each one in the
explorer.
