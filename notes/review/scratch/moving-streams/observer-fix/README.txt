The measurement in studies/light_two_rays.py corrected, 15 December 2026, at the user's word. Stage 2 of
notes/moving-streams-design.md found that its measured took each of the model's near rays with the flow at the
observer when that ray arrived, 1.5 to 1.9 s after the reference ray at 0.6 AU, while general relativity's angle used
one observer, moving with the flow when the reference ray arrived. It now has one observer measure both rays in the
model too, and stops if a near ray reaches the observer in another region than the reference ray (none did). The
summary now gives the step, the integrator and three decimals. studies/eccentric_light.py measures through it.
Everything is run from the project folder; the outputs below are each run's printed output, with its time.

light_0.6_0.001.out       light_two_rays.py 0.6 0.001, all the cases: logs/modelChecks/lightTwoRays_2026-12-15_16-15-59
                          (14 minutes on 8 processes, beside the eccentric run). Two decimals.
light_0.6_0.0005.out      light_two_rays.py 0.6 0.0005, the pages' step: lightTwoRays_2026-12-15_16-29-41 (27 minutes,
                          beside the eccentric run). Two decimals, which left two of the pages' figures, 23.35 and
                          23.55 uas, unclear to round, so the study was made to print three and run again:
light_0.6_0.0005_3dp.out  the same, three decimals: lightTwoRays_2026-12-15_17-02-15 (14 minutes, alone). Every
                          figure agrees with 16-29-41's to the two decimals both give: the rays are the same. This is
                          the run the pages' figures come from.
grt.py, grt_2.0_0.002.out general relativity in one potential's time (engine/carried.py FreeFallTurning, jacobi 0,
                          its lapse kept) beside model 3.2, with rays 2 AU long, at the step 0.002, the run behind One
                          Potential's "general relativity itself ... comes out 13 microarcseconds" (audit28's
                          light_corrections.py, lightTwoRays_2026-11-27_17-40-16, -12.58 uas at 1 R_J):
                          lightTwoRays_2026-12-15_16-56-39 (4 minutes), -12.49 uas, so the page now says 12.
                          python3 notes/review/scratch/moving-streams/observer-fix/grt.py 2.0 0.002
eccentric_0.6_0.001.out   EL_CASES='corrected, one clock' eccentric_light.py 0.6 0.001: logs/modelChecks/
                          eccentricLight_2026-12-15_16-15-59 (45 minutes, beside the light runs).

Before and after, each angle less general relativity's in uas, at 1 / 10 R_J (before: lightTwoRays_2026-11-27_17-20-27
at 0.0005, _17-05-25 at 0.001, and eccentricLight_2026-12-14_17-02-34):

  one potential, model 3.2, 0.0005         +0.37 / -0.13        +0.982 / +0.369
  one potential, model 3.2, 0.001          +1.10 / +0.35        +1.71 / +0.86
  the turning flow, flat (3.B), 0.0005     -9.35 / +23.24       -9.223 / +23.346
  the turning flow, curved (3.C), 0.0005   -9.11 / +23.44       -8.984 / +23.547
  Jupiter held still, curved (2.2), 0.0005 +0.10 / +0.13        +0.108 / +0.127
  the carried flow, flat, 0.0005           +199913.68 / +181958.83   +199913.701 / +181958.846
  corrected, one clock, circle, 0.0005     +0.646 / +0.540      +0.664 / +0.554
  corrected, one clock, ellipse, 0.0005    +0.641 / +0.529      +0.663 / +0.547
  GR in one potential's time, 2 AU, 0.002  -12.58 / -3.99       -12.49 / -3.92

Each moved by what the change in the flow at the observer predicted (../stage2-checks/observer_others.py and
observer_2au.py) to within the figures given, but for the carried flow's 200,000 uas, which moved by -0.04 to +0.02
uas, and Jupiter held still, which moved by under 0.01 uas. No worker processes were left after the runs.
