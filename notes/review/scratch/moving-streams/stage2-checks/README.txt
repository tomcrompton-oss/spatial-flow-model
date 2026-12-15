Stage 2's checks (notes/moving-streams-design.md, "Stage 2: moving streams on circles"). Scratch scripts, not part of
the repository's studies. Each is run from the project folder with python3 and prints what it finds.

streams_turning.py's STREAMS_FLOWS had two values at first: smooth (each stream's flow from a bicubic through its
table, SmoothAction, then the default) and table. The bicubic did not converge as the step was halved (jumps.py,
where_jumps.py), so the Sun's stream is now fitted to its own paths in two boxes round the light (StripAction,
strip_check.py), and that, strips, is the default. smooth is now called bicubic, and the checks below that used it
ask for it by that name. The study now measures both rays with one observer, not each with the flow when it arrives
as light_two_rays.py does (observer_check.py, observer_others.py).

reach.py         Along light_two_rays.py's three rays (1, 10 and 100 R_J), with the engine's turning table (3 AU from
                 each body): one potential's region is Jupiter's all the way, and the Sun's branch reaches none of it.
                 Jupiter's branch's flow is 2 to 7.5 m/s from the gradient of its table's S.
reach2.py        The same with the table taken out to 6 AU: both branches reach all three rays, and one potential's
                 seam crosses them 0.40 to 0.44 AU before Jupiter. The Sun's branch's flow is 0.1 to 7 m/s from the
                 gradient of its S 0.4 to 0.6 AU from Jupiter, but 12 to 780 m/s 0.05 to 0.1 AU from it, where the
                 table's cells (0.016 AU by 0.12 AU at Jupiter) hold little of Jupiter's pull on that stream.
same.py          Jupiter's branch near the light is the same in the 3 AU and 6 AU tables: its directions are identical
                 and its S (less the offset) differs by 2 m^2/s^2, the rounding of the 6 AU table's offset.
timing.py        One ray at the step 0.002: about 18 s in GR, 28 s in the flow model, 80 s in GR written in a stream's
                 time; a switch out of the Sun's stream and back into it works.
energy_check.py  At four switches from Jupiter's stream to the Sun's (0.1 to 0.5 AU from Jupiter), the rule's momentum
                 carries the energy the rule predicts, H (1 + d(phi_Sun - phi_Jupiter)/dt / c^2): to 7e-14 to 7e-13
                 with the bicubic streams, 3e-14 to 1.1e-12 with the Sun's stream fitted in strips (the default
                 now: the same jumps in time and turns), and to 3e-13 to 2e-12 with the table's flows
                 (STREAMS_FLOWS=table). The jump in time is 0.29 to 0.32 s and the light turns by 5.4e-5 to 6.2e-5 rad.
                 With the table's flows, the gradient of the table's S is 0.9 to 18 m/s from each stream's flow there
                 (its interpolation round the body is linear, its directions' error second order), which is why the
                 first version's momentum change used the flows themselves: 1 m/s at a switch would turn the light by
                 3.3e-9 rad, about 690 uas. With the smooth streams the flow is the gradient, by construction.
curl.py          The curl of each stream's flow along the three rays, and 1/c times its integral, which is how far it
                 turns the light, to first order. With the table's flows (the default) the Sun's stream's curl turns
                 the light by tens of uas before and after Jupiter, and by 5e4 to 2e6 uas within 0.3 AU of it, where
                 its table's columns are 0.016 AU apart. So the Sun's stream beyond 0.3 AU of Jupiter would put the
                 angle off by about +335 uas at 1 R_J and +312 at 10 R_J; the quick look found +305 and +289 (at the
                 step 0.002, which adds about 3). With STREAMS_FLOWS=bicubic the flows are gradients, so what it finds
                 for them is the check's own error: see the end of this file.
partial.py       The angles from a streams_turning.py run's rays.log so far, for every carrier and step whose rays are
                 done: python3 partial.py <the run's folder>. Set STREAMS_FLOWS as the run had it.
smooth_check.py  The smooth action (streams_turning.py SmoothAction) against the 6 AU table. At the table's nodes it is
                 the table's S, to 2e-13. Along the rays its gradient is within 0.3 m/s of the table's flow beyond
                 0.3 AU of Jupiter (0.65 m/s on the 100 R_J ray), in either stream. Nearer Jupiter, in the Sun's
                 stream, it is up to 750 m/s off (6,800 m/s just beyond 0.05 AU on the 100 R_J ray), where the table's
                 own S and flow disagree as much (reach2.py). Its curl by central differences is 3e-14 to 3e-12 /s in
                 the Sun's stream, and 2e-10 to 1.4e-8 /s close to Jupiter in Jupiter's: the flow is the gradient of a
                 continuous S, so that is the check's own error. The fit's second derivatives jump between its cells,
                 which near Jupiter are 2e5 m across, the same as the differences.
smooth_streams.py
                 How well each smooth stream keeps Bernoulli's equation along the rays, e = phi_T - U + |u0|^2/2, which
                 is 0 for a true stream, and what the flow model takes wrongly for its time's rate. |e|/c^2 is 2e-14 to
                 6e-14 in Jupiter's stream all along the light. In the Sun's it is 2e-14 to 1e-13 beyond 0.3 AU of
                 Jupiter, 5e-13 at 0.2 to 0.3 AU, 4e-12 at 0.1 to 0.2 AU, 9e-10 at 0.05 to 0.1 AU and 2e-8 within
                 0.05 AU. Then one coarse ray (step 0.02) in each form, in Jupiter's stream all the way and with the
                 Sun's beyond 0.3 AU of Jupiter: the two forms' rays end within 0.1 m of each other, in both.
quick_table_flows_rays.log, quick_table_flows_summary.log
                 The quick look with the table's flows, the first version (STREAMS_FLOWS=table, the step 0.002, five
                 carriers), in which a change to the Sun's stream moved the angle by hundreds of uas.
loops.py         Whether the curl that curl.py finds near Jupiter is real. With STREAMS_FLOWS=bicubic curl.py finds
                 nothing in the Sun's stream (under 1.4 uas), but in Jupiter's it finds -1,610 uas at 1 R_J, -49 at
                 10 R_J and +12 at 100 R_J, all within 0.3 AU of Jupiter, from a flow that is the gradient of a
                 continuous S and so has no curl. loops.py goes round squares 2e6 and 2e7 m a side, centred where the
                 1 and 10 R_J rays pass Jupiter, on 4,000 points a side. The smooth streams' circulation there is nil,
                 1e-16 to 3e-14 /s over the square's area, which is the integration's own error. The table's flows in
                 Jupiter's stream give 1e-13 to 5e-13 /s, which over the 1e9 m or so near Jupiter would turn light by
                 well under 0.1 uas. So curl.py's figures for Jupiter's stream close to Jupiter, with either flows, are
                 its own error: its differences, 2e5 m across, straddle the fit's cells there, and the fit's second
                 derivatives jump between cells. Its figures for the Sun's stream away from Jupiter, where the cells are
                 0.016 AU wide, stand. And the smooth S's gradient agrees with its values' differences 100 m across to
                 1.4e-5, their rounding.
jumps.py         Why the bicubic streams' angles did not settle as the step was halved (the full run with them, exact
                 form, Jupiter's stream all the way, 10 R_J: +8.714, -10.093 and +1.873 uas at the steps 0.002, 0.001
                 and 0.0005, where the table's flows had given +3.22, +0.14 and -0.15). The midpoint rule's error from
                 a jump [J] in the light's force, J = d(u . n)/dx across the ray, is up to half the jump times the
                 step's time, all of one sign, so its total does not fall as the step squared. Along the 10 R_J ray,
                 within 3e9 m of Jupiter, the bicubic's J in Jupiter's stream jumps 1,941 times, by up to 5.9e-8 /s;
                 the table's flow 11,449 times, but by only 1.2e-10 /s. In the Sun's stream after Jupiter (0.1 to
                 0.6 AU) both jump by about 1e-9 /s.
where_jumps.py   Where the bicubic's jumps are: of Jupiter's stream's 1,941 near Jupiter, 1,728 are at its columns (up
                 to 5.9e-8 /s, the median 2.1e-8) and 50 at its rows (up to 1e-9). So the fault is in its slopes round
                 the body, which are central differences, most likely because S changes so much round Jupiter: in
                 the turning frame it carries Jupiter's own motion, about 13 km/s times the distance across. This is
                 why the Sun's stream was then fitted to its own paths instead, and Jupiter's stream left to the
                 engine's flow, which converges.
strip_check.py   The Sun's stream fitted in two boxes round the light (streams_turning.py StripAction): 2,400 of its
                 paths, traced from 0.6 AU short of Jupiter's distance with steps 1e-4 in log distance, each counted
                 until it comes within 0.03 AU of Jupiter, and a Chebyshev series of degrees 20 in x and 32 in y fitted
                 to their S and gradient by least squares. It is built in 3.4 s. On paths it was not fitted to, its
                 gradient is within 1e-5 m/s and it keeps Bernoulli's equation to 1e-18 of c^2. Every 0.005 by 0.01 AU
                 cell of both boxes has paths in it. Along the three rays it keeps Bernoulli's equation to 4e-20 to
                 2e-18 of c^2, and the table's flow is 0.02 to 0.1 m/s from it beyond 0.4 AU of Jupiter, 0.3 to 1.4
                 m/s at 0.2 to 0.4 AU and 4 to 33 m/s at 0.08 to 0.2 AU: the table's error.
coarse_summary.log
                 The study with the strips at the step 0.02, four carriers, to see that it runs. The Sun's stream
                 beyond 0.1 AU of Jupiter was 305 to 342 uas from Jupiter's stream all the way, in both forms alike,
                 but at that step Jupiter's stream all the way is itself 289 to 386 uas from general relativity.
halving_summary.log
                 Then the exact form, two carriers, at the steps 0.01, 0.005 and 0.0025. The difference between the
                 carriers goes -78.5, -19.2 and -4.8 uas at 10 R_J (-87.9, -21.6 and -5.1 at 1 R_J), falling by 4 each
                 time the step halves, as the midpoint rule's does, to +0.04 uas extrapolated (+0.36 at 1 R_J). Each
                 carrier alone looks uneven only because their errors are of opposite sign. These two logs measure as
                 light_two_rays.py does; with one observer each difference is 0.47 uas (10 R_J) and 0.58 uas (1 R_J)
                 lower (observer_check.py).
observer_check.py
                 Why, in the full run logs/streamsTurning/streamsTurning_2026-12-15_08-47-51, light that ended in the
                 Sun's stream came out 0.62 to 0.69 uas (1 R_J) and 0.32 to 0.39 uas (10 R_J) above light that ended
                 in Jupiter's, in both forms. light_two_rays.py's measured, which the study then copied, measures each
                 of the model's rays with the flow at the observer when that ray arrives, but both of GR's rays with
                 the flow when the reference ray arrives. The near rays arrive 1.859 s (1 R_J) and 1.537 s (10 R_J)
                 after it, and meanwhile Jupiter's stream there changes by 8.9e-4 and 7.4e-4 m/s, -0.610 and -0.504
                 uas across the ray; the Sun's by 4.9e-5 and 4.1e-5 m/s, -0.03 uas. With one observer for both rays in
                 the model, or each ray's own in GR, the two agree to 0.001 uas. python3 observer_check.py <run> [forms]
observer_others.py
                 The same in the other studies that use light_two_rays.py's measured, from the change in the flow at
                 the observer between the straight lines' arrival times. light_two_rays.py at 0.6 AU: one potential
                 (turning J = 0, flat or Einstein's space, the One Potential page's model 3.2) -0.610 and -0.504 uas;
                 the turning flow with its own Jacobi constant (3.C) -0.126 and -0.106; the carried flow -0.017 and
                 -0.014. eccentric_light.py at its own 0.3 AU, where the rays stay in Jupiter's region, -0.77 to -0.82
                 and -0.65 to -0.70 uas; at 0.6 AU, where the observer is in the Sun's region (stage 3's figures),
                 -0.02. FreeFallTurning with jacobi 0, with its lapse or without (audit28's "GR in the turning time"
                 and "one potential with its corrections"), also -0.610 and -0.504. So audit28's light runs at 0.6 AU
                 (light_f*.out), with that taken out: model 3.2 +0.98 and +0.37 uas at the step 0.0005 (the page's
                 0.4 and 0.1), +0.78 and +0.20 at 0.00025, +0.71 and +0.15 extrapolated; GR in the turning time +0.21
                 and +0.35, then -0.01 and +0.18.
remeasure.py     A run's rays measured again by the study as it stands, its pool fed from the run's rays.log, without
                 tracing them: STREAMS_FOLDER=<new> python3 remeasure.py <run>. Used on the 08-47-51 run's rays once
                 the study measured with one observer, before the rerun (09-43-21) did the same in full.
observer_2au.py  observer_others.py's estimate for light_two_rays.py at other ray lengths, with general relativity in
                 one potential's time (FreeFallTurning, jacobi 0) added. At 2 AU the near rays arrive 0.558 and 0.462 s
                 after the reference, and one potential's angles move by -0.089 and -0.074 uas, the turning flow's by
                 -0.005, the carried flow's by 0.001. python3 observer_2au.py [H in AU ...]

The measurement was then corrected in light_two_rays.py itself, at the user's word, and the studies run again: see
../observer-fix/README.txt.
