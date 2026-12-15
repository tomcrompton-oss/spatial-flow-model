# Using the Players and the Simulator

Most pages on this site have simulations built into them. This page is a short guide to using them as you read,
and to the simulator that made them.

## A player

A player is a simulation that has already been run, shown in the page. It draws the paths of particles and light,
the bodies, and usually the flow of space behind them.

Here is one: a particle in orbit close to a black hole. Its orbit (solid) turns a little further each time round,
while the orbit that Newton's gravity gives (dashed) stays where it is.

<iframe src="../../viewer/index.html?player&run=../runs/strongOrbit/orbit.full.json" width="100%" height="520" loading="lazy" title="A precessing orbit"></iframe>

*A player. Press play to replay the run.*
[Open full screen](../../viewer/index.html?run=../runs/strongOrbit/orbit.full.json){ target=_blank }

The controls under the plot are these, from left to right.

| Control | What it does |
| :---: | --- |
| <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle fill="currentColor" stroke="none" cx="5" cy="6" r="1.6"/><circle fill="currentColor" stroke="none" cx="5" cy="12" r="1.6"/><circle fill="currentColor" stroke="none" cx="5" cy="18" r="1.6"/><path d="M10 6h10M10 12h10M10 18h10"/></svg> | **Together or in turn** switches between playing all the paths together and playing them one after another. It appears only when a run has more than one path. |
| <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5v14"/><path d="M19 6.5v11L10.5 12z"/></svg> | **Restart** stops the replay and goes back to the start, with nothing drawn yet. |
| <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path fill="currentColor" stroke="none" d="M8.5 5.5c0-.8.9-1.3 1.6-.9l9 6.1c.6.4.6 1.3 0 1.7l-9 6.1c-.7.4-1.6-.1-1.6-.9z"/></svg> | **Play** replays the run, and the same button pauses it. A run takes 20 seconds at normal speed. |
| <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 6.5v11L13.5 12z"/><path d="M19 5v14"/></svg> | **End** stops the replay and shows the whole run. |
| <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.4-5.7"/><path d="M20 4v5h-5"/></svg> | **Loop** makes the replay start again each time it reaches the end. |
| <svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/></svg> | **Full screen** opens the same run in the explorer, where everything about it can be changed. |
| ×1 | **The speed menu** slows the replay down to a tenth of normal speed, or speeds it up to ten times. |
| <svg viewBox="0 0 48 24" width="44" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12h42"/><circle fill="currentColor" stroke="none" cx="30" cy="12" r="4.5"/></svg> | **The slider** can be dragged to any moment of the run. The time beside it is the time in the run. |

[Replay](../tools/viewers/replay.md) says more about each of them.

A player stays fitted to its run. It does not pan or zoom. Some players show two views side by side, for example an
orbit on the left and a graph of something measured from it on the right.

On a phone, a player leaves out the numbers along the upright axis and starts with its legends half open, to give
the plot more room. The small arrow beside a legend opens it fully. A player with two views also has a button that
puts one view above the other.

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

Every control has help that appears when the pointer rests on it. [The Viewer](../tools/viewers/index.md) describes all of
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

[Running Your Own Simulations](../tools/running-your-own.md) explains each of these, and
[The Simulator](../tools/simulator.md) describes how the code is built.

## Which model to trust

The site builds its model in steps, and many players show a model that was later replaced. That is deliberate: the
failures are part of the story. The caption under each player says which model it shows.

- A model with a **number**, such as 2.1 or 3.2, was kept.
- A model with a **letter**, such as 2.A or 3.B, was tried and dropped.
- **The full model** is all the kept steps together. It agrees with general relativity on every test it was run on.
  [The Model, Step by Step](../conclusion/step-by-step.md) lists what is in it.

## Three things to try

- **Fall into a black hole.** [Black Holes](../part1/black-holes.md) has a player of a traveller who falls in and
  sends signals back. Replay it slowly, and watch each signal take longer to climb out than the last.
- **Bend light past a black hole.** [The Bending of Light](../part1/tests/bending.md) has a player of light passing a
  black hole of one solar mass. Open it full screen and compare how much the nearest rays bend in the flow model and
  under Newtonian gravity.
- **Watch two stars spiral together.** [Part 5](../part5/losing-energy-through-the-flow.md) has a binary losing energy to gravitational waves, beside
  a ring of free particles stretched by the waves it sends out.

## Every run in one place

[Results](../tools/results.md) lists every run published with the site, with a link that opens each one in the
explorer.
