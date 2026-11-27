# Area 4b: Every claim, Parts 3 and 4

Reviewer: Claude Fable 5.2, cold. Pages covered: everything under `docs/part3/` and `docs/part4/` (ten pages).
Every claim is in `notes/review/claims-b.csv` (201 rows: 145 supported, 47 overstated, 7 contradicted, 2 unsupported).
This file gives the findings behind every row that is not "supported", and a few notable supported ones.

## Top findings

1. **Major. The light-past-Jupiter results depend on a ray length the page doesn't give; at the study's own default
   the pass at 1 Jupiter radius becomes a miss.** (`docs/part3/one-potential.md:46-55, 93-94`)
2. **Major. "The rows below it are computed in the model's own form" is not what the study does; and the "1" rows for
   one potential are general relativity's equations compared with themselves.**
   (`docs/part4/moving-with-its-own-space.md:52, 62, 75-80, 109`)
3. **Major. "The Moon hardly needed" the moving potentials is contradicted by the project's own log (k = +0.77
   without them).** (`docs/part4/moving-with-its-own-space.md:70`, `docs/part4/conclusion.md:22`)
4. **Major. "It is general relativity" appears four times without "to the first order beyond Newton".**
   (`docs/part3/conclusion.md:24, 43-44`, `docs/part4/bodies-moved-by-the-flow.md:7`, `docs/part4/conclusion.md:6`)
5. **Major. "One potential" in the Part 3 tables is two different codes, and the Moon's is general relativity's own
   metric re-timed.** (`docs/part3/one-potential.md:86-103`)
6. **Major. Two claims on One Potential have nothing behind them on the page:** the derivation with moving bodies, and
   "for light those corrections are too small to matter". (`docs/part3/one-potential.md:81-86`)
7. **Major. The "moves with its own space" checks start the flow symmetric about the body, so the average close in is
   largely built in.** (`docs/part4/moving-with-its-own-space.md:24-34, 82-103`)
8. **Minor, factual. Jupiter passed about 14 of its radii from the quasar in 2002, not "a few".**
   (`docs/part3/one-potential.md:40`)
9. **Minor. The scorecards drop the caveat that the Moon's k is resolved only to about 0.02.**
   (`docs/part3/conclusion.md:37`, `docs/part4/conclusion.md:36`)
10. **Minor. "Curving space doubles every error": not the centre's (0.17 to 0.18 m/s²).** (`docs/part4/conclusion.md:15`)
11. Smaller items: 12 to 17 below.

**Not done.** I did not rerun `lapse_moon.py` (90 days, long, and another reviewer was running it),
`light_two_rays.py`, `lapse_moving.py`, `turning_eikonal.py` or `carried_bodies.py`; those claims are checked against
their logs only. I did not check the derivations (re-timing general relativity's metric; `FreeFallTurning`) by hand.
Literature values (Cassini, lunar laser ranging, Hulse–Taylor) are from memory, not looked up; Area 7 should confirm
them. Fomalont and Kopeikin's figures I checked against their abstract.

## How each claim was checked

**Rerun (bounded with `perl -e 'alarm …'`), output compared with the published summary:**

| Study | Result |
| --- | --- |
| `studies/binary_regularized.py` (sympy; 3 minutes on a shared machine) | identical to `logs/modelChecks/binaryRegularized_2026-11-26_21-34-31`: the four averages round the Earth, the five values of $A$, the four turning ratios |
| `studies/eccentric_bodies.py` | identical, line for line, to `docs/runs/eccentricBodies/summary.log` |
| `studies/frame_dragging.py` (about 8 minutes on a shared machine) | identical to `docs/runs/frameDragging/summary.log`: all four orbits, both spins, the no-spin rows, the Lense–Thirring and Kerr ratios |
| `studies/moving_bodies.py` | identical to `docs/runs/movingBodies/summary.log` for the lines the pages quote: 26.1–52.3 m/s², 1.2–1.6 × 10⁻⁸ m/s², +3.7064 × 10⁻⁹, −1.8874 × 10⁻¹⁵, 574.8 km in 150 s, 100.6 km in 145 s |

**Read only (log or published summary against the page):** everything else. The logs used are named in the CSV's
source column. Every number on the ten pages that has a log matches it to the figures quoted, with the exceptions
listed below.

## Findings

### 1. The Jupiter test's numbers depend on an undisclosed ray length (major)

- **Where:** `docs/part3/one-potential.md:46-55` (first table), `:93-94` (pass table); `docs/part3/conclusion.md:36`.
- **What is wrong:** the page says the simulation "sends two rays from far away past Jupiter". The published numbers
  come from `logs/modelChecks/lightTwoRays_2026-11-26_15-48-17`, run with "the emitters and the observer 0.6 AU either
  side". The study's default is 2 AU (`studies/light_two_rays.py:37`), and the project's own 2 AU run
  (`lightTwoRays_2026-11-21_21-46-53`) gives different answers:

  | Model | 0.6 AU (published) | 2 AU (study default) |
  | --- | --- | --- |
  | Jupiter held still, space curved, 1 / 10 radii | +2.11 / +1.56 µas | +0.53 / +0.42 µas |
  | Turning flow, space curved, 1 / 10 radii | −2.65 / +21.98 µas | +611,863 / +583,324 µas |
  | One potential, 1 / 10 radii | +4.08 / +2.55 µas | **−11.97** / −2.02 µas |

- **Why it matters:** the page's bar is "about 10 µas". At 2 AU one potential is 12 µas off at 1 Jupiter radius, so
  "✅ 4.1 µas off" is a pass at one chosen geometry. The turning flow's "22.0 µas, twice the precision" is likewise a
  number set by the ray length (it is 0.6 arcseconds at 2 AU). Neither length is the real one: the Earth was about
  6 AU from Jupiter and the quasar is at infinity. A result that moves by more than the bar when the rays are
  lengthened hasn't converged on what the telescopes measure.
- **The fix:** say the ray length on the page and in the "The code" line (`light_two_rays.py 0.6`). Run one
  potential at several lengths (0.6, 1, 2, 4 AU), show whether the difference from general relativity settles, and
  report that. If the 12 µas at 2 AU is the missing post-Newtonian corrections (finding 6) or the tables' accuracy,
  say which. Until then the one-potential ticks for Jupiter should read "passes at 0.6 AU; −12 µas at 1 radius at
  2 AU".
- **Checked by:** reading both logs. Not rerun. **Confidence:** high that the logs say this; I could not tell whether
  the 2 AU difference is physics or numerical.

### 2. The circular-binary table: what is computed and what is argued (major)

- **Where:** `docs/part4/moving-with-its-own-space.md:52` (first row), `:62-63`, `:75-80`, `:109`;
  `docs/part4/conclusion.md:21, 39-41`; `docs/conclusion/step-by-step.md:89`; `docs/appendix-a/models.md:90`.
- **What is wrong:**
  - "The rows below it are computed in the model's own form." They are not. `studies/binary_regularized.py` computes
    all five rows the same way: from general relativity's harmonic-time 1PN Lagrangian
    (`v²/2 + U + ε(v⁴/8 + 3/2 U v² − U²/2 + ψ − 4 g U_j v_j)`), with terms switched off. The row "without each body's
    potential carried" is "GR less 4 U_j"; "the other body's field alone" is the same Lagrangian with one body's
    potentials. Nothing is computed in the model's time or from the engine's flow. The study's docstring says so
    ("so each body moves as a regularized geodesic of GR's harmonic 1PN metric (less 4 U_j without rule 5)").
  - The first row, "One potential, with all its corrections: −3 + η", is therefore general relativity's 1PN metric
    giving general relativity's two-body result (Einstein–Infeld–Hoffmann). It checks the algebra, not the model. The
    page does say "What the first row computes is general relativity's first post-Newtonian spacetime, rearranged"
    and "That step is argued, not computed", which is honest, but the row's label and bold type say the opposite.
  - The second table's column "The orbit's turning / general relativity's: one potential = 1" is general relativity's
    Lagrangian coefficients divided by themselves (`advance()`: `gr = k(1 − 3η, 3 + η, η, 1)`). It isn't a result.
  - Scorecard, `:109`: "✅ 1, worked out exactly for circles" under "A binary's orbit turning". A circular orbit has
    no closest point to turn. What is worked out for circles is the orbital frequency ($A$). The turning ratio comes
    from the two-body Lagrangian by a perturbation formula for eccentric orbits, with coefficients entered by hand.
  - `docs/appendix-a/models.md:90` says "each body a geodesic of the one potential's metric": same point.
- **Why it matters:** the central Part 4 claim ("general relativity's orbit exactly") rests on an argued step. The
  page admits it in one sentence and then presents the tables as if the model had been computed.
- **The fix:**
  - Relabel row 1: "General relativity's first post-Newtonian spacetime, each body's own field averaged away (one
    potential with all its corrections is this spacetime re-timed: argued)".
  - Replace `:62-63` with: "Every row is computed in general relativity's own time, by removing terms from its
    spacetime; that the model's time gives the same averaged motion is argued, not computed."
  - In the second table, drop the "one potential" column or head it "general relativity's equations (argued for one
    potential)".
  - Scorecard `:109` and `part4/conclusion.md:32`: "✅ 1: argued; the circular orbit's frequency worked out exactly".
  - Better: do the computation in the model's own metric (`FreeFallTurning`'s form) in sympy, which would turn the
    argued step into a computed one.
- **Checked by:** rerun (output identical) and reading the code. **Confidence:** high.

### 3. "The Moon hardly needed" the moving potentials (major)

- **Where:** `docs/part4/moving-with-its-own-space.md:70`; `docs/part4/conclusion.md:22` ("one correction the Moon
  hardly needed").
- **What is wrong:** the project ran the Moon without them:
  `logs/modelChecks/lapseMoon_90d_differenced_2026-11-22_09-15-45`, model "GR in the turning time, chi, no lapse, no
  moving": k = +0.83 (60 s), +0.77 (zero step), 0.49–0.66 m left. With them the published run gives k = +0.01 and
  0.036 m. So without the moving potentials the Moon loses most of its de Sitter turn.
- **Why it matters:** the sentence makes the moving potentials look like something only the binary reveals. The
  Moon's test already depends on them: the Earth's own potential carried at 30 km/s is in the Moon's equation of
  motion.
- **The fix:** rerun "no moving" with `order=4` at 120 and 60 s (the settings the page's numbers use) and quote it;
  then change the sentence to what it shows, likely "The Moon needed it too: without it k = +0.8".
- **Checked by:** reading the log. **Confidence:** medium. That run used the midpoint rule, whose result for the full
  model the same week was noisy (k between −0.18 and +0.25, 0.1–0.6 m). The size of the shift (0.8) is well above
  that noise, but I have not rerun it.

### 4. "General relativity" without the order (major)

- **Where and what:**
  - `docs/part3/conclusion.md:5`: "a flow that is general relativity for any number of bodies at rest".
  - `docs/part3/conclusion.md:23-24`: "it is general relativity in the time of clocks falling with space".
  - `docs/part3/conclusion.md:43-44`: "because it is general relativity, re-timed by clocks falling with space".
  - `docs/part4/bodies-moved-by-the-flow.md:6-7`: "is general relativity for bodies on given paths".
  - `docs/part4/conclusion.md:5-6`: "general relativity for bodies on given paths".
- **Why it matters:** everything built and tested is first post-Newtonian. `docs/part3/dynamic-models.md:7` and
  `docs/part4/conclusion.md:43-44` say so; these five sentences don't. This is the brief's own example of an
  overstatement.
- **The fix:** add "to the first order beyond Newton" to each.
- **Checked by:** reading. **Confidence:** high.

### 5. "One potential" is two codes, and the Moon's is general relativity re-timed (major)

- **Where:** `docs/part3/one-potential.md:86, 92-103`; `docs/part3/conclusion.md:35-37`.
- **What is wrong:** the "One potential" column joins two different models (`docs/appendix-a/models.md:66-67`):
  - light past the Sun and Jupiter: the J = 0 flow with space from the constraint, **without** the post-Newtonian
    corrections (`FlowSpacetime(flow, transverse='constraint')`);
  - the Moon: `FreeFallTurning(lapse=False, chi=1, jacobi=0.0)`, general relativity's 1PN metric written in the
    flow's time ("GR in the turning time, chi, no lapse" in the log).
  The Moon's result, k = +0.01 and 3.6 cm, therefore shows that the re-timing of general relativity's metric was
  coded correctly. It doesn't test a flow built independently. The project's earlier log
  (`lapseMoon_90d_differenced_2026-11-21_21-53-39`) has the Moon in the light tests' model ("turning J = 0,
  Einstein's space"): k = −106,478, 97 km left. That may be table accuracy rather than physics; I couldn't tell.
- **Why it matters:** a reader takes the column as one model passing five tests. The "The code" line and the
  sentence "it does so because it is general relativity, re-timed" do point at this, but the table doesn't.
- **The fix:** split the column or footnote it: "light: the flow without its post-Newtonian corrections; the Moon:
  with them, taken from general relativity's metric in this time". Say in the text that the Moon's pass is a check of
  the re-timing. Area 5 should judge the test itself.
- **Checked by:** reading the logs, `models.md` and the study's docstring. **Confidence:** high on the two codes.

### 6. Two unsupported claims on One Potential (major)

- **Where:** `docs/part3/one-potential.md:81-86`.
- **What:**
  - "The same steps work with the bodies going round each other. They give Bernoulli's equation above with J = 0, the
    same clocks and the same curved space, plus small corrections". No page shows these steps and no study is named
    for them here (`studies/flow_field_equations.py` and `studies/field_from_bodies.py` appear to be the checks, and
    `docs/conclusion/from-outside.md` discusses them).
  - "For light those corrections are too small to matter". No run compares light with and without them. The 2.5–4 µas
    left for Jupiter (and −12 µas at 2 AU) could be exactly these terms: the moving-body term in light's deflection is
    of order v/c of the bending, which is the 50 µas effect the test is about.
- **The fix:** name the study and link the Conclusion page for the first. For the second, run light past Jupiter in
  `FreeFallTurning` and quote the difference, or say "not run".
- **Checked by:** reading. **Confidence:** high that the page gives no source; medium on the physics remark.

### 7. The "moves with its own space" checks are close to true by construction (major)

- **Where:** `docs/part4/moving-with-its-own-space.md:24-34` (round the Earth), `:82-103` (off circles);
  `docs/part4/conclusion.md:20, 35`; `docs/conclusion/step-by-step.md:122-124`.
- **What is wrong:**
  - Round the Earth: `engine/turning.py` `LocalTurningFlow.launch` starts the Earth's paths at 1 km, radially, with
    the same speed rule every way, about an Earth at rest in the turning frame. The average at 1,000 km being
    10⁻¹⁰ m/s mostly reflects that start; the run shows the Sun's tide doesn't disturb it out to 300,000 km.
  - Off circles: `studies/eccentric_flow.py` launches each body's paths at 0.001 a "equally every way" about the
    body's velocity; the nearest ring measured is at about 0.002 a. It also builds the flow "at Newton's order" (its
    first line), which the page doesn't say.
  - So "close in it goes to zero: each body moves with its own space on any orbit" (`:100-101`) is a statement about
    how the flow was started, checked two launch radii out, on four orbits.
- **Why it matters:** the argued step to general relativity's two-body equations leans on this "fact about the flow".
  The test supports "a flow with this property exists and stays smooth", not "the model's flow has this property".
- **The fix:** say how the flow is built ("each body's flow is started the same in every direction about the body's
  velocity; the test is that the other body's tide leaves the average unchanged as the ring shrinks"), say "at
  Newton's order", and change "on any orbit" to "on the orbits tried" (`part4/conclusion.md:20` already does;
  its scorecard row `:35` says "any orbit").
- **Checked by:** rerun of `eccentric_bodies.py` (identical) and reading the code. **Confidence:** medium. I read the
  launch code and docstrings, not the whole of both flows.

### 8. Jupiter's distance from the quasar in 2002 (minor, factual)

- **Where:** `docs/part3/one-potential.md:40`: "Jupiter passed within a few of its own radii of a distant quasar".
- **What is wrong:** Fomalont and Kopeikin (2003) give the closest approach as 3.7 arcminutes. Jupiter's radius then
  was about 16 arcseconds, so about 14 radii.
- **The fix:** "passed within 4 arcminutes of a distant quasar, about 14 of its own radii", with the citation. It also
  bears on the test: the simulation's 1-radius ray is far closer than anything measured.
- **Checked:** against the paper's abstract (ApJ 598, 704; arXiv astro-ph/0302294): "within 3.7′", radial deflection
  1190 µas, retarded term 51 µas. 1190 µas is the grazing value (16.3 mas) divided by 13.7, the same answer.
  **Confidence:** high.

### 9. Scorecards drop the Moon test's resolution (minor)

- **Where:** `docs/part3/conclusion.md:37` ("measured: under 0.01 … ✅ 0.01"); `docs/part4/conclusion.md:36`;
  `docs/part4/moving-with-its-own-space.md:112`.
- **What is wrong:** `one-potential.md:95, 100-102` says the method resolves about ±0.02 (general relativity itself
  gives +0.02). The scorecards show 0.01 ticked against "under 0.01" with no caveat.
- **The fix:** add "(the method resolves about 0.02)" to the row label, as `one-potential.md:95` has it.

### 10. "Curving space doubles every error" (minor, contradicted)

- **Where:** `docs/part4/conclusion.md:15`.
- **What is wrong:** it doubles the turning error (0.166 → 0.333) and η (−0.76 → −1.56). The centre's acceleration
  goes from 0.173 to 0.176 m/s², as the same page's scorecard shows (0.17, 0.18).
- **The fix:** "Curving space doubles the first and the last."

### 11. "Passes lunar laser ranging" for the turning flow (minor, overstated)

- **Where:** `docs/part3/carrying-the-flow.md:61`; `docs/part3/curving-the-turning-flow.md:3-4`.
- **What is wrong:** only the cos D term of a radar range to a mirror held in the turning frame is run (1.8 × 10⁻⁸ m).
  `studies/lapse_moving.py`'s docstring says a held mirror "is not a fair test here" with moving bodies, and One
  Potential then shows the same flow failing the Moon's real orbit. The same output has terms up to 3.3 × 10⁻⁵ m at
  other angles, harmless but unquoted.
- **The fix:** "passes lunar laser ranging's Sun term" in both places (as `one-potential.md:3` and
  `part3/conclusion.md:15` already say), and a clause that the Moon's own orbit is tested two pages on.

### 12. Cassini's limit: page and study disagree by two (minor)

- **Where:** pages say 0.01 mas at 2 solar radii (`curving-the-turning-flow.md:10, 53`); `studies/lapse_moving.py`
  prints "Cassini: 2.3e-5 of the bending, 0.0200 mas at 2 R_sun"; `studies/turning_eikonal.py` prints 0.010.
- **What:** the bending goes as (1 + γ)/2, so 2.3 × 10⁻⁵ in γ is 1.15 × 10⁻⁵ of 870 mas: 0.010 mas. The pages are
  right and the stricter of the two; the study's header is wrong.
- **The fix:** correct the header in `studies/lapse_moving.py` (0.0100 mas, and "1.15e-5 of the bending").

### 13. The binary's three-figure ratios rest on extrapolation (minor)

- **Where:** `docs/part4/each-body-in-the-others-flow.md:32-39`.
- **What:** at 2000 and 4000 steps an orbit the ratios are 1.054 and 1.138; "taken to zero step" gives 1.166. The
  correction is 3% of the answer and assumes the error is exactly second order. The conclusions (17% too fast;
  doubled when curved; error growing as η) hold comfortably, and the light-body value (1.007 at 0.01) fits an error
  linear in η. The third figure isn't shown to be good.
- **The fix:** one run at 8000 steps to confirm, or quote "1.17" and "1.33".
- **Checked by:** reading the log; not rerun.

### 14. Frame dragging: what agrees with Kerr, and with Part 1 (minor to major, overstated)

- **Where:** `docs/part4/spinning-bodies.md:33-34, 49, 61-64`; `docs/part4/conclusion.md:25-26, 37`;
  `docs/conclusion/step-by-step.md:97, 105, 126`.
- **What is wrong:**
  - "Half the difference is the part that comes from the spin": it is the part odd in the spin. The even part (spin
    squared) also comes from the spin. The model's swirl is first order in the spin, and the study doesn't compare the
    even part with Kerr's. In the published summary, at spin 0.5 and 55–100 M, the mean of the two orbits is 0.28377
    against 0.28348 with no spin.
  - "In the plane, for the orbits run, the two agree" and "the same frame dragging Part 1's river model gave": the
    study compares with exact Kerr (`engine/exact.py`), not with Part 1's river model, and only the odd part.
  - "turn by exact Kerr's amount" / "are exact Kerr's" (`step-by-step.md:126`): agreement is 1.0000 in three cases and
    0.9997 in the fourth. The Part 4 scorecard prints "1.0000" only.
  - `:49`: "Lense and Thirring's … gives 4% less … and 19% less". The model is 4.0% and 19% **more** than
    Lense–Thirring, so Lense–Thirring is 3.8% and 16% less.
  - `:24-25`: "the model's curved space and corrections reduce to Part 1's flat river in other coordinates" holds to
    first post-Newtonian order only, and the run uses exactly flat space and the exact river: it is Part 1's
    Schwarzschild river plus a swirl.
- **The fix:** "the part odd in the spin"; "agrees with exact Kerr's to 3 parts in 10⁴"; "16% less"; scorecard
  "0.9997–1.0000, the part odd in the spin"; and one line saying the spin-squared part isn't compared.
- **Checked by:** reading the summary and the study. **Confidence:** high.

### 15. "All three tests show it, growing with how alike the masses are" (minor, overstated)

- **Where:** `docs/part4/each-body-in-the-others-flow.md:93`.
- **What:** the centre's acceleration is 0.07 at ratio 0.01, 0.17 at 0.1 and zero at equal masses; the falling pair is
  run at one ratio. Only the turning grows with likeness.
- **The fix:** "All three tests show it; the orbit's turning grows with how alike the masses are."

### 16. The carried flow's cost is larger than the page says (minor)

- **Where:** `docs/part4/each-body-in-the-others-flow.md:19-22`.
- **What:** the page gives the Moon's k = +0.47 as the cost. The same flow is 200,000 µas off for light past a moving
  Jupiter (`lightTwoRays_2026-11-26_15-48-17`, "carried, flat"), which `docs/appendix-b/one-time-or-many.md:22`
  reports. A link there would be honest and cheap.

### 17. Small wording and number points

- `docs/part3/one-potential.md:112`: "stays within 10 cm": the largest is 10.5 cm (0.1048 m). "As close as general
  relativity itself": 5.3 against 4.9 cm rms, 10.5 against 8.0 cm largest. Say "about 10 cm, close to".
- `docs/part3/one-potential.md:102`: "3.6 cm … is at the method's floor" (2.9 cm): 25% above it. "Close to".
- `docs/part3/one-potential.md:98`: "passes everything the turning flow passed": Newton's g, the clocks and lunar
  ranging's Sun term were not rerun for one potential (blank in the scorecard). Say "every test it was run on".
- `docs/part3/curving-the-turning-flow.md:30`: "by the same amount at every distance": 9.60, 9.59, 9.25. "Nearly".
- `docs/part3/curving-the-turning-flow.md:63`: "so does Newton's gravity": run for the flat turning flow only.
- `docs/part3/carrying-the-flow.md:40`: "A ball let go 100 km up … falls 100.6 km": the last step overshoots.
- `docs/part3/carrying-the-flow.md:57`: "the accuracy of the flow's tables" is asserted; 9 × 10⁻⁵ m/s² is 170 times
  the Sun's tide there.
- `docs/part4/bodies-moved-by-the-flow.md:37`: "to 1 part in 10⁴" reads as the precision of the fall; it is the limit
  on η.
- `docs/part4/moving-with-its-own-space.md:48`: $A = -3 + \eta$ is for the harmonic-coordinate separation; say so.
- `docs/part4/conclusion.md:50-52`: no circular binary has been run through the engine either; "worked out exactly"
  is algebra on general relativity's metric (finding 2).
- Reproducibility: the "The code" lines don't give the arguments the published numbers need (`light_two_rays.py 0.6`;
  `lapse_moon.py 90 differenced order=4 'steps=120|60'` with the model list; `carried_bodies.py`'s `--flat --curved`).

## "Argued" and "not run" labels

| Claim | Where labelled | Where the label is missing |
| --- | --- | --- |
| Eccentric binary's turning, the centre, the Nordtvedt effect for the final model | `moving-with-its-own-space.md:102-103, 110-111`; `part4/conclusion.md:33-34, 39-41, 50-52`; `step-by-step.md:122-124` | none found |
| The re-timing step for the circular binary | `moving-with-its-own-space.md:62`; `part4/conclusion.md:39-40` | `moving-with-its-own-space.md:52, 109, 116`; `part4/conclusion.md:21`; `step-by-step.md:89`; `appendix-a/models.md:90` (finding 2) |
| Periastron without the moving potentials: from equations, not a run | `moving-with-its-own-space.md:72-73`; `part4/conclusion.md:39` | fine |
| Spin off the plane, spin in a binary | `spinning-bodies.md:73-77`; `step-by-step.md:125` | fine |
| The derivation of one potential with bodies moving | nowhere | `one-potential.md:81-86` (finding 6) |
| "For light those corrections are too small to matter" | nowhere | `one-potential.md:86` (finding 6) |

## Numbers that appear on more than one page

| Number | Pages | Agree? |
| --- | --- | --- |
| 26–52 m/s² | `carrying-the-flow.md:14, 41`; `part3/conclusion.md:32`; `step-by-step.md:72` | yes |
| 3.7 parts in 10⁹ | `carrying-the-flow.md:42`; `part3/conclusion.md:33` | yes |
| 9.60 / 9.6 mas | `curving-the-turning-flow.md:19, 53`; `part3/conclusion.md:18, 35`; `step-by-step.md:77` | yes |
| 0.0012 and 0.0000 mas | `curving-the-turning-flow.md:53`; `one-potential.md:92`; `part3/conclusion.md:35` | yes |
| Jupiter: 22.0, 21.8, 2.5 µas | `one-potential.md:52, 94`; `part3/conclusion.md:36` | yes (21.8 is the flat flow, only in the scorecard) |
| The Moon: k 0.49, 0.01; 0.036 m | `one-potential.md`; `part3/conclusion.md:37`; `step-by-step.md:83`; `part4` scorecards | yes |
| The Moon in the carried flow: +0.47 | `each-body-in-the-others-flow.md:20`; `moving-with-its-own-space.md:112`; `part4/conclusion.md:36` | yes |
| 1.166, 1.333, 0.17, 0.18, −0.76, −1.56 | Part 4 pages and scorecards | yes |
| 0.33 without the moving potentials | `moving-with-its-own-space.md:80`; `part4/conclusion.md:32`; `step-by-step.md:90` | yes |
| 3 × 10⁻⁸ of its speed | `moving-with-its-own-space.md:91`; `part4/conclusion.md:35`; `step-by-step.md:122` ("about 10⁻⁸") | yes |
| Frame dragging table | `spinning-bodies.md:42-45`; `step-by-step.md:100-102`; `part4/conclusion.md:37` | yes, but the scorecard gives 1.0000 for a row that includes 0.9997 |
| Cassini 0.01 mas | Part 3 pages | yes; the study `lapse_moving.py` prints 0.0200 (finding 12) |
| 11 cm (Part 2's lunar term) | `carrying-the-flow.md:61`; `part2/curved-space.md:25` | yes |
| Centre accelerating 0.17, 0.07 m/s² | `each-body-in-the-others-flow.md:59-60`; `appendix-b/each-body-separately.md:30-31` | same figures for two different models (carried flow; operator splitting). Probably the same physics, but worth a check that Appendix B's row wasn't copied |
| 3.5 metres a year (Hulse–Taylor) | `moving-with-its-own-space.md:117`; `part4/conclusion.md:55` | yes; uncited |

## Reruns: last word

All four reruns finished inside their limits and reproduced the published numbers exactly: `binary_regularized.py`,
`eccentric_bodies.py`, `frame_dragging.py` and `moving_bodies.py`. Their output is in
`notes/review/scratch/area4b/*.out` and the new folders under `logs/`. Nothing was published. In finding 14,
"Checked by" is now rerun as well as reading. The rerun confirms the numbers; it doesn't change any verdict, since
every non-supported verdict is about what a number means, not its value.

The claims CSV is written by `notes/review/scratch/area4b/make_csv.py`.
