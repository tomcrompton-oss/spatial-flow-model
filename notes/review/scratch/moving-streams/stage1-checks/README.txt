Checks made on stage 1 of notes/moving-streams-design.md (studies/streams_carrier.py), 14 December 2026, after its
run logs/streamsCarrier/streamsCarrier_2026-12-14_18-42-42/, and the run with no grid (STREAMS_FORM=exact)
logs/streamsCarrier/streamsCarrier_2026-12-14_20-21-35/. Scratch: not part of the website or the repository.
The scripts were run from the scratchpad, /private/tmp/claude-501/s/536642335003/scratchpad/stage1_diag/, which is
where they read and write the .npz files; copy them back there, or change the folder in them, to run them again.

switch_check.py   a mass changing stream by crossClock, checked on the spot at 28 places: its velocity in harmonic
                  time is kept to 0.0001 m/s; the two streams' energies for the same motion differ by up to 3e5 J/kg
paths.py          mass path 1 (along the line, 0.25 D from it): circle left and line 90 at 0.05 and 0.025 s, and
                  general relativity by Runge and Kutta at 0.05 and 0.025 s (the .npz files)
paths2.py         circle left and line 90 at 0.0125 s; circle right, right alone and circle left swapped
look.py, look2.py, look3.py, look4.py   where those paths part from general relativity's; three steps; the
                  sideways drift along the path for five carriers
exact.py          the same mass path with streams written exactly in their own flow's time (no chi grid); its class
                  became streams_carrier.py's ExactStreams (STREAMS_FORM=exact)
exact_light.py    light with those streams: two equal bodies, path 0; ten to one, paths 0 and 4
form_check.py     the study's two forms against the figures above: 0.033 m (exact) and 46.897 m (unit)
third_step.py     with no grid, a third, shorter step for the two largest light figures and the largest mass figure
                  of the run with no grid: light, ten to one, line 20, path 0, and two equal bodies, circle right
                  swapped, path 0, at 2, 1 and
                  0.5 ms; the mass along the line, circle left, at 0.05, 0.025 and 0.0125 s; general relativity's light
                  by Runge and Kutta at 0.5 ms, and at 0.25 ms for ten to one (the third_*.npz files)
third_look.py     extrapolated from each two of those steps (third_look.out): 0.402 -> 0.032 m, 0.193 -> 0.043 m, and
                  0.896 -> 0.026 m for the mass, so what the run leaves is mostly the step's next order. general
                  relativity's light at 0.25 ms moves nothing by a millimetre
