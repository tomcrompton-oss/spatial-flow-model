Stage 4 of notes/moving-streams-design.md: the checks on studies/streams_eccentric.py's streams, each stream worked
out from its own body's path and fitted round the light. Run from the project folder; each prints what it finds, and
the .out files hold what they printed. The .npz files are the fitted streams, which the light runs can reuse
(STREAMS4_FITS); they are left out of the repository.

polar_circle.py    Jupiter's stream round Jupiter on stage 2's circles, fitted at three moments, against paths it was
                   not fitted to, against the 6 AU turning table's flow, and against FreeFallTurning's (which is the
                   engine's LocalTurningFlow within 3e9 m of Jupiter).
streams_circle.py  Both streams on the circles: the fits against paths they were not fitted to, Jupiter's polar fit
                   against its boxes where both reach, and both against stage 2's (the table's flow for Jupiter's,
                   StripAction for the Sun's). Saves streams_circle.npz.
sun_vs_strip.py    Where the Sun's stream from streams_circle.py and StripAction differ, on a grid along the light.
sun_circle.py      The Sun's stream rebuilt with a finer survey and larger boxes, with how well its paths cover each
                   box, against StripAction again.
jupiter_circle.py  Jupiter's stream on circles as the study now builds it (one survey for both boxes, widened), with
                   how well its paths cover each box, against the paths held out.
jupiter_between.py Where Jupiter's stream on the ellipse (streams_ellipse.npz) misses new paths most, round Jupiter:
                   at the polar fit's inner edge, 3e7 m, inside the planet.
jupiter_boxes_between.py
                   The same in Jupiter's boxes, with 12000 new paths at a quarter of the light's crossing.
sun_ellipse.py     The Sun's stream on the ellipse as the study now builds it, against new paths at five moments.
                   Saves sun_ellipse.npz.
sun_boxes_between.py
                   Where that Sun's stream misses new paths most: at its box's inner edge beyond Jupiter, on paths
                   that pass 0.032 to 0.038 AU from Jupiter. Given an orbit and a streams file it checks those
                   instead: sun_boxes_between_circle.out is the full run on circles.
compare_runs.py    The full runs' summaries, carrier by carrier, beside stage 2's. compare_runs.out is its output for
                   the two full runs.
full_ellipse.out, full_circle.out
                   What the full runs printed (their folders are in logs/streamsEccentric/).
sun_vs_strip_fullrun.out
                   sun_vs_strip.py on the full circle run's streams.
streams_ellipse.py Both streams on the ellipse (e = 0.5, the Sun held still, Jupiter at periastron as the light
                   passes): the fits against paths they were not fitted to, at the three moments fitted and at two
                   between, and Jupiter's polar fit against its boxes. Saves streams_ellipse.npz.

The quick light checks are runs of studies/streams_eccentric.py on the streams in streams_circle.npz (whose Sun's
stream was fitted in the smaller boxes, before the change that sun_circle.py checks, so only carriers that use
Jupiter's stream alone were run on it), each in its own folder with its build.log, rays.log and summary.log:

light_circle_quick     the exact form, Jupiter's stream all the way, the step 0.002 only (about a minute on 4 processes)
light_circle_jupiter   both forms, Jupiter's stream all the way, the three steps (5 minutes on 8 processes)
light_ellipse_jupiter  the same on the ellipse, on streams_ellipse.npz (8 minutes on 7 processes, on a busy machine)

streams_circle.npz and streams_ellipse.npz hold Jupiter's stream as first built, with the coarser survey of its boxes,
and the Sun's stream fitted in stage 2's smaller boxes (whose corners its paths did not reach; do not use it).
streams_ellipse.py's checks of the Sun's stream are of that first build, which is why they are poor at the boxes'
edges; sun_ellipse.py's are of the build the study now makes.

local_r0.py        engine/turning.py's LocalTurningFlow, which studies/streams_turning.py's exact form used within
                   3e9 m of Jupiter: its Jacobi constant is +76 m^2/s^2, not 0. The offset is the same at half the step,
                   but only by chance: a separate session traced it to rounding in the running total of ln r that
                   steps the paths outward (the design note's "Stage 4"). It goes when the paths start 1000 km from
                   Jupiter's centre instead of 1 km.

polar_circle.out was printed again for this folder, by the same script. The first prototype of the paths was a
scratch script outside the repository and is not kept.
