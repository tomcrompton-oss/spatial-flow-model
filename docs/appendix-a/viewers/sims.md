# Sims and Studies

The **Sim** menu, in the [studio](studio.md), sets up and runs simulations, runs the studies, and follows them.
Everything it starts runs in its own process, so it carries on if the studio or its server is closed.

## New sim

**New sim…** sets up a simulation of one particle moving round fixed bodies. It starts from Mercury's orbit round the
Sun, and **Sim from selected result…** starts from the selected result instead: a sim's exact setup, or another run's
bodies, start and velocity.

- **Name**: the run's files are named after it, with the date and time.
- **Calculator**: how the particle is moved, by one of the engine's calculators.
- **Units**: the units the distances, velocities and masses are typed in. Changing a unit converts what is typed, so
  the values stay the same.
- **Bodies**: each body's mass and place, whether it is black (space flows in) or white (space flows out), and its
  spin, $a/M$ from −1 to 1, which only the Kerr calculator uses. **Add body** adds one, and **Remove** takes one away.
- **Start** and **Velocity**: where the particle starts, and its velocity as seen from far away.
- **Steps**: **Fixed dt** takes every step dt seconds long. **Adaptive** makes each step move at most a fraction of the
  distance to the nearest body, and never longer than dt.
- **A row every**: the seconds between the rows written to the csv.
- **End at** and **or at**: one or two ends: an elapsed time, the particle's own time, closer than a distance to a
  body, further than a distance from every body, or a number of orbits. The run stops at whichever comes first.

**Estimate** works out about how long the run will take, from a quick run with larger steps or from the orbit's period.
**Run** works out the same the first time it is pressed, and starts the run the second time.

## Watching a sim run

A sim started in the studio is drawn as it runs. Its path grows about once a second, with an arrow where the particle
is now, its orbits are listed as they complete, and its background is worked out at the start. The view follows the
path until it is moved by hand, and then stays where it is put. A strip in the header shows the run's progress.

When the run finishes, the finished run takes the place of its live drawing. A run that is cancelled or stops is left
drawn as far as it got.

## Run study

**Run study…** runs one of the study files in `studies/`, the ones the pages' runs come from. It shows each file's
description, which says what the study tests and how long it takes.

The four files that hold several named studies (`orbits.py`, `light.py`, `descents.py` and `two_bodies.py`) also
offer a choice of study and its parameters, each starting at its default. A value can be any expression of the
constants and calculators, as on the command line, such as `1.025*AU`. Anything else a study reads from its command
line can be typed under **Arguments**.

A study runs in its own process, under `scripts/studio.py`, which keeps its status file up to date. Its output goes to
`logs/.sims/<id>.out.txt`, and the strip in the header shows how long it has been running. Its files go where the study
puts them, under `logs/`. When it finishes, a study that wrote one view opens it, and one that wrote several lists them
in **Sims…**. A study that writes csv files with no view gets one view of all of them.

Studies aren't drawn as they run: they write several files, some from worker processes, and say only at the end which
belong together.

## Sims…

**Sims…** lists the sims and studies started from the studio, and the sims started from the desktop viewer, newest
first, with each one's state and progress. A running sim can be watched (**Watch**) or stopped (**Cancel**), and a
finished one opened (**Open**) or added to what is open (**Add**). For a running study it shows the last line of its
output. **Cancel** stops a study and any worker processes it started.

## Where the files go

A sim's files go to `logs/<name up to its first _>/<name>_<date and time>`: its `.csv` and `.log`, its setup as
`.json`, and a view (`.full.json`, `.config.json` and `.prefs.json`) so that it opens like any other run. Its status
file is in `logs/.sims/`, with the desktop viewer's sims.
