Stage 4, its second half: the densities, the waves and the net flow of space (studies/streams_waves.py).
The write-up is "The waves" in notes/moving-streams-design.md, in stage 4.

- full.out: the first full run's printed output, logs/streamsWaves/streamsWaves_2026-12-15_23-07-59/, with numpy's
  warnings about places that have no value. It ran the check with the bodies held still, the circles and the
  ellipses, but not the net flow, which was added while it ran. On the ellipse for masses 1 and 0.1, at seven
  eighths of an orbit, it left the darkest place blank. There the lighter body's stream proper reaches the places
  round it twice, by a path that goes the long way round as well as the direct one, and that version of the study
  left such places out.
- ellipse-light.out: the ellipse for masses 1 and 0.1 again, logs/streamsWaves/streamsWaves_2026-12-16_00-18-28/,
  with the most direct path taken where a stream proper reaches a place twice. Every other moment is as before.
- net.out: the net flow of space, logs/streamsWaves/streamsWaves_2026-12-16_00-52-57/. A first try stopped on its
  second case. On circles, a cell of the grid of paths that arrive late, after a loop round the other body, can hold
  a place it has no path through, because neighbouring paths there land up to 7 D apart. Newton's method then lands
  on the direct path instead. The study now counts a folded sheet only where Newton's method finds a folded path to
  within 10 m, and gives the sum over the streams proper and the sum over every sheet each at its own places.
- darkest_place.py: reads a run's summary.log and, for the ellipse with masses 1 and 0.1, sets S_0 - S_1 at the
  darkest place against its value for the bodies held still the same distance apart. It also finds how much of the
  difference is the term each stream gains from its own body's motion along the line between the bodies,
  -V_k.(x - X_k). Run it as
      python3 notes/review/scratch/moving-streams/stage4-waves/darkest_place.py logs/streamsWaves/streamsWaves_2026-12-16_00-18-28/summary.log
