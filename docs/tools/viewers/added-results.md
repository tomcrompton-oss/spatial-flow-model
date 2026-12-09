# Added Results

**Add…**, at the top of the [Results panel](results.md), opens a dialog that makes new results from those open. Each
is a value drawn against t, and appears in the list like any other result. Several values can be ticked at once, and
each becomes its own result. An added result is drawn in the colour of the result it is made from, so each line
matches its path.

## A difference between two results

The first result less the second, at the first one's times, with the second interpolated to them. It can be:

- the distance between them;
- the difference in their distances from the origin;
- the difference in x, or in y.

## Each orbit

One value for each whole orbit the result's log gives:

- its periapsis and apoapsis distances;
- their directions, counted on round, so a precessing orbit's periapsis direction keeps rising;
- the periapsis's shift from the orbit before, in seconds of arc;
- the period, the eccentricity and the semi-major axis.

Each is drawn as a line through a dot for each orbit. A result needs whole orbits in its log for these, and a value
that can't be made says why when the pointer rests on it.

## Along the path

A value at each row of the result's first path:

- the distance from the origin, or from the result's first body;
- the speed, and the radial speed;
- the angle gone round the body.

## Where they are measured from

Distances and angles are measured from the result's first body, or from the origin if it has none.

Added results are made again on **Reload**, kept in a copied view, and kept in a link ([Sharing](sharing.md)).
