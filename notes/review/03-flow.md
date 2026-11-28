# Area 3: Flow of the document

Reviewer: independent subagent, Area 3. Method: every in-scope page read once in nav order (Parts 1–6, the two
Conclusion sub-pages, Appendix B in full; Appendix A's index and Models in full, the rest of A and Appendix C by
headings and openings). Cross-references checked with grep. **Nothing was rerun**: every finding here is from reading
the pages. Page lengths are from `notes/review/scratch/area3/lengths.py`.

## Top findings (most severe first)

1. **Part 1's relativistic procedure is not what the model does where a flow has swirl, and the page's own worked
   example is such a flow. The correction is only in Appendix B.** (F1, major; pass to Areas 4 and 5.)
2. **The flow's first post-Newtonian corrections are never stated in Part 3, but Part 4, Spinning Bodies, Part 5 and
   the Conclusion all rely on them by name** ("each body's potential carried at its velocity", "Part 3 found…"). (F2,
   major.)
3. **Seams (4,511 words, the longest page, 36% of Part 2) sits between Potential Flow and Curved Space, breaks their
   hand-off, and uses curved space, $T = t + S/c^2$, moving bodies and "an earlier model" before any is introduced.**
   (F3, major.)
4. **Part 5 is stale and off-pattern:** it still says curved space is "to be written up", uses different vocabulary
   and notation from Parts 1–4, and compresses a whole Part into one page with no opening, scorecard or conclusion.
   (F4, major.)
5. **Einstein's constraints, and the three studies behind "What Comes From Outside", appear only in the Conclusion.**
   The Conclusion sub-pages introduce new results and a second justification for curved space that Part 2 never
   mentions. (F5, major.)
6. **Pacing is inverted against weight:** Part 1 (known physics) is 14,000 words; Parts 3, 4 and 5, which carry the
   site's own claim, are 11,000 together. (F8, major.)
7. Part 4's first model uses a flow Part 3 never built (F6); Part 3 uses the constant $J$ two pages before the
   equation that defines it, and detours through a model it then discards (F7).

**Not got to:** Appendix A's Simulator, Viewers, Results and File Formats pages and Appendix C's References were only
skimmed (headings and openings), so duplication inside them is unchecked. I did not build the site, so nav rendering
(e.g. how the single-page Parts 5 and 6 appear) is unchecked. I did not read `engine/carried.py`, so F6 is from the
pages' wording alone.

---

## Page lengths, in nav order

Words = everything in the file; prose = without tables, image alt text, players and code.

| Page | Words | Prose | Diagrams | Players | Comment on weight |
| --- | --- | --- | --- | --- | --- |
| Synopsis (unwritten) | 56 | | | | |
| Preface (unwritten) | 47 | | | | |
| **Part 1** | **13,998** | | | | |
| Hypothesis | 454 | 419 | 1 | 0 | right |
| Mechanics of Spatial Flow | 750 | 678 | 2 | 0 | right |
| Newtonian | 1,569 | 1,331 | 2 | 2 | long for a result the reader expects; the apple table could shrink |
| Special Relativistic | 668 | 587 | 2 | 1 | **short for its weight**: it is the model's core rule (see F1) |
| The Four Clocks | 793 | 706 | 1 | 0 | right |
| The Four Tests (index) | 157 | 157 | 0 | 0 | right |
| Redshift | 621 | 496 | 1 | 1 | right |
| Bending | 812 | 524 | 1 | 1 | right |
| Precession | 866 | 604 | 1 | 2 | right |
| Shapiro | 1,065 | 790 | 1 | 1 | right |
| Black Holes | 2,882 | 2,250 | 3 | 3 | long; "There and back again" is about 900 words |
| Rotating Black Holes | 1,076 | 923 | 1 | 2 | right |
| White Holes | 1,760 | 1,236 | 4 | 3 | **long for a self-declared aside** |
| Conclusion | 525 | 525 | 0 | 0 | right |
| **Part 2** | **12,446** | | | | |
| The Two Body Problem | 792 | 702 | 1 | 0 | right |
| Hollow Sphere | 2,019 | 1,671 | 2 | 2 | long but earns it |
| Potential Flow | 1,294 | 961 | 2 | 2 | right |
| Seams | 4,511 | 2,928 | 6 | 7 | **far too long for the main line** (F3) |
| Curved Space | 1,626 | 1,195 | 3 | 2 | right |
| Deriving Curved Space | 716 | 716 | 0 | 0 | right for a skippable derivation |
| Multiple Bodies | 766 | 552 | 1 | 1 | **thin**: Newtonian tests only (F10) |
| Conclusion | 722 | 546 | 0 | 0 | right |
| **Part 3** | **4,567** | | | | |
| Dynamic Models | 804 | 531 | 1 | 0 | right |
| Carrying the Flow | 818 | 581 | 1 | 1 | short: two models in one page |
| Curving the Turning Flow | 754 | 496 | 2 | 1 | a whole page for a model dropped on the next (F7) |
| One Potential | 1,553 | 1,106 | 3 | 1 | **short for its weight**: the final flow gets one paragraph (F2) |
| Conclusion | 638 | 471 | 0 | 0 | right |
| **Part 4** | **4,536** | | | | |
| Bodies Moved by the Flow | 533 | 375 | 1 | 0 | right |
| Each Body in the Others' Flow | 1,020 | 829 | 1 | 2 | right |
| Moving With Its Own Space | 1,378 | 969 | 1 | 1 | **short for its weight**: the central two-body result |
| Spinning Bodies | 926 | 756 | 1 | 1 | right |
| Conclusion | 679 | 493 | 0 | 0 | right |
| **Part 5** – Gravitational Waves | **1,883** | 1,632 | 0 | 3 | **much too dense**: four questions, one page (F4) |
| **Part 6** – Hawking and Unruh Radiation | **1,520** | 1,203 | 3 | 1 | right |
| **Conclusion** | **3,650** | | | | |
| Conclusion (unwritten) | 124 | | | | |
| The Model, Step by Step | 1,677 | 1,084 | 0 | 0 | right, but step 4.2 is out of proportion (F13) |
| What Comes From Outside | 1,849 | 988 | 0 | 0 | not a conclusion: new results (F5) |
| **Appendix A** | **7,934** | | | | reference material; length is fine |
| **Appendix B** (six pages) | **2,552** | | | | 300–500 words each: right |
| **Appendix C** | **3,010** | | | | fine |

---

## Findings

### F1. The relativistic procedure and its example are corrected only in an appendix — major

- **Where:** `docs/part1/mechanics/special-relativistic.md:29-56`; `docs/part1/mechanics/index.md:38-40`;
  against `docs/appendix-b/step-and-geodesic.md:3-6, 17-31` and `docs/appendix-a/simulator.md` ("The step", the
  paragraph after the code: "Two earlier steps are kept for comparison… the same only where the flow has no swirl").
- **What is wrong:** Part 1 presents step 6 with relativistic addition, "$\mathbf w \Rightarrow \mathbf w \oplus
  (\mathbf u_2 - \mathbf u_3)$", as the model's mechanics, and illustrates it with light crossing regions flowing
  "downwards ever faster to the right", where "the photon's path curves… ending at $v = (0.75c, -0.14c)$". Appendix B
  says that for exactly this flow the true path (the geodesic) "keeps its velocity through space and is simply carried
  down", ending at $(1.00c, -0.80c)$ with 0° of turning, and that the simulator steps on momentum for that reason. The
  default calculator in Appendix A's Models is `step='momentum'`.
- **Why it matters:** the one page that defines the relativistic rule shows, as its only example, a case where that
  rule and the model part company; and the rule the reader is told is not the rule the simulations run. A reader has
  to reach the last page of Appendix B to learn this. It is also used later without warning: Spinning Bodies
  (`part4/spinning-bodies.md:68-69`) and Part 5's waves across the plane rely on the momentum step.
- **Fix:** move the substance of "The Step and the Geodesic" into Part 1. On Special Relativistic, either (a) replace
  the regions example with one in a flow without swirl (e.g. light past a single body), or (b) keep it and add a
  reader's note directly under it: the procedure is exact for flows with no swirl, which is every gravitational flow
  until Spinning Bodies; for a flow with swirl the true path differs, as the dotted line shows; the simulator uses the
  form that is right for both. Then the Appendix B page can stay as the detail.
- **Confidence:** high that the pages disagree as quoted (read, not rerun). Whether the Part 1 example counts as a
  wrong claim ("Thomas precession") is for Areas 4 and 5.

### F2. Part 3's corrections are used by name later but never stated — major

- **Where:** `docs/part3/one-potential.md:84-86` is the only statement: "plus small corrections to the flow, of the
  first order beyond Newton, from the bodies' motion". Later uses:
  `docs/part4/moving-with-its-own-space.md:52-53` ("One potential, with all its corrections"; "without each body's
  potential carried at its velocity"), `:69-70` ("one of the small corrections to the flow that Part 3 brought in");
  `docs/part4/spinning-bodies.md:10-11` ("Part 3 found that the flow needs each body's potential carried at its
  velocity"); `docs/part5.md:78-79`; `docs/conclusion/step-by-step.md:19, 79-83` (step 3.3, which links to One
  Potential as its page); `docs/conclusion/from-outside.md:78-80`.
- **What is wrong:** `grep "carried at its velocity\|moving potential" docs/part3` returns nothing. The three
  corrections (the flow slowed slightly; the correction that keeps clocks slowed only by their speed; each body's
  potential carried at its velocity) are first listed in the Conclusion's step 3.3. Step 3.3 is a numbered step of
  the model with no section of its own anywhere in the main text.
- **Why it matters:** this is the step at which, by the site's own account, "the model is general relativity's whole
  first post-Newtonian metric" (`step-by-step.md:26`). Part 4's key table and Spinning Bodies' whole argument rest on
  a term the reader has not been shown. It is also where "nothing new is put in" is hardest to see.
- **Fix:** add a section to One Potential after "The model: one potential", titled e.g. "The flow's corrections",
  that names each correction in words, says what fixes it, and says which test needs it (the Moon; the binary). The
  text of `step-by-step.md:79-83` is nearly the right paragraph. Better still, add a short page "Deriving One
  Potential" to Part 3, parallel to Deriving Curved Space, since `one-potential.md:81-86` and
  `moving-with-its-own-space.md:57-60` both say "the same steps work" without showing them.

### F3. Seams: wrong place, forward references, too long — major

- **Where:** `docs/part2/seams.md` (whole page), `mkdocs.yml` nav; `docs/part2/potential-flow.md:112-115`;
  `docs/part2/curved-space.md:3-4`; `docs/part2/conclusion.md:50-56`.
- **What is wrong:**
  - *Hand-off broken.* Potential Flow ends "That is where Curved Space begins", and Curved Space opens by picking up
    from Potential Flow. Seams sits between them. Part 2's Conclusion treats Seams as a postscript ("The first was an
    open question… Seams finds that this is bookkeeping").
  - *Used before introduced.* Curved space (`seams.md:18-20`, `:66-67`, every table "against general relativity");
    "the first order beyond Newton" (`:19`); the flow's time "$T = t + S/c^2$" (`:103`, `:192`, `:305`), which is
    derived two pages later in Deriving Curved Space; a moving body with "its flow carried with it" and "general
    relativity's own coordinates" (`:208-219`), which are Part 3; "An earlier model… light past a moving Jupiter"
    (`:235-236`), which is Part 3 and Appendix B; "how Part 3 moves bodies" (`:243`).
  - *Length.* 4,511 words, 7 players, 6 diagrams. The page's own note calls it "the hardest part of the whole model"
    and it arrives before the model's main line (flat fails, curved passes) is finished.
  - *Vocabulary.* "the engine" six times (`:47, 63, 71, 80, 91, 325`); every other main page says "the simulation".
- **Why it matters:** a reader following the argument loses the thread for 4,500 words at the point where Part 2's
  central result is one page away, and meets the conclusion of that result ("the model *is* general relativity to
  the first order beyond Newton", `:18-19`) as an aside before it is shown.
- **Fix:**
  1. Move Seams to after Multiple Bodies, directly before Part 2's Conclusion. Then curved space and
     $T = t + S/c^2$ are in hand, and the Conclusion's "What is left" reads in order.
  2. Split it. Keep in the main text: Why there is a seam; Where the seam is; Crossing the seam (rule plus the
     "Paths crossing" table); What a seam means; In brief (about 1,800 words). Move to a new Appendix B page ("More on
     Seams"): Somewhere else?; Round and round (the per-step energy table); Without the rule; The rule away from seams;
     In other frames of reference. Those last two need Part 3's moving bodies in any case.
  3. Give Potential Flow's line 62 the forward promise ("Seams, at the end of this Part, takes both up").
  4. Replace "the engine" with "the simulation".

### F4. Part 5 is stale and does not follow the pattern of Parts 2–4 — major

- **Where:** `docs/part5.md` throughout.
- **What is wrong:**
  - `:51-52`: "in the model as it now stands space *is* curved (Einstein's constraint sets its shape round the
    bodies; [to be written up](part2/curved-space.md))". Curved space was written up three Parts earlier, and Part 2
    derives it by re-slicing, not from the constraint (see F5).
  - "GR" 14 times; Parts 2–4 and 6 write "general relativity" throughout.
  - Terms and symbols with no introduction: TT (`:19`, `:82`), $K_{ij}$ and $D_i$ (`:75-78`), "Einstein's constraints
    and part of the second equation" (`:78-79`), EIH (`:142`), $x$ (`:148`, `:179`), Peters, Peters and Mathews,
    octupole, current quadrupole, near zone.
  - `:139`: "each moves with the regular part of its own space"; Part 4's rule is "averaged over a small sphere".
  - `:115`: Bernoulli as "$\partial\phi/\partial t + \tfrac12|\mathbf u|^2 = -\Phi$, with $\mathbf u = \nabla\phi$";
    `part3/one-potential.md:64` has "$= \Phi + J$" (see F12).
  - No "Where we are", no test-fail-fix structure, no scorecard, no conclusion page, although Part 4's Conclusion
    (`part4/conclusion.md:54-56`) sets it up as the next Part in the same series. It is one page (`part5.md` at the
    top level, not `part5/`), where Parts 1–4 have 5 to 14.
  - `:156-158`: the player under the Hulse–Taylor table "moves by Newton plus the reaction", not by the model; a
    reader will take the player as the run behind the table.
- **Why it matters:** this Part holds one of the site's headline numbers (0.999991) and the intended reader, who has
  been carried carefully through Parts 1–4, cannot follow it. It also reads as written before Parts 2–4 took their
  present form, so its account of what "the model already uses" does not match them.
- **Fix:** rewrite as a Part of four or five pages on the Part 2–4 pattern: an opening (where we are, the four
  questions, the tests ahead); A Wave Is a Flow of Space (both directions); Where Waves Come From; Losing Energy
  Through the Flow (including Hulse–Taylor); a Conclusion with a scorecard and "What is left" (already drafted at
  `:177-187`). Remove "to be written up". Use Part 4's wording for the bodies' rule. Say in the caption's first words
  that the player is illustrative.

### F5. Results and arguments that appear only in the Conclusion sub-pages — major

- **Where:** `docs/conclusion/step-by-step.md:15` (step 2.2 "comes from: Einstein's Hamiltonian constraint"),
  `:64-66` ("with flat space that constraint fails by 13% typically and up to 82% between two bodies; with this space
  it holds to 10⁻¹⁰"), `:19` and `:81` (momentum constraint, Raychaudhuri's equation);
  `docs/conclusion/from-outside.md:35-65, 98-121`; against `docs/part2/curved-space.md:53-57`.
- **What is wrong:**
  - Part 2 gives one source for curved space: general relativity re-timed (Deriving Curved Space). The Conclusion
    gives another, Einstein's Hamiltonian constraint, with numbers from `studies/constraints.py` that are on no
    main-text page. `grep -i constraint` over Parts 1–4 finds one hit (`part4/spinning-bodies.md:28`). Part 5
    (`:51`, `:78`) also assumes the constraint account.
  - "What Comes From Outside" is not a summary. It introduces three studies (`ball_law.py`, `field_from_bodies.py`,
    `constraints.py`), a new organising idea (the "ball law"), and the best explanation on the site of why every flat
    flow passes Newton and fails at the next order (`from-outside.md:58-65`). That explanation is what a reader of
    Part 2's scorecard wants at the time.
- **Why it matters:** a conclusion should not be where a reader first meets evidence. As it stands, the answer to
  "is anything in the Conclusion sub-pages essential to the main argument?" is yes: the constraint check on curved
  space, and the list of corrections (F2).
- **Fix:**
  1. Add a short section to Curved Space (or to Deriving Curved Space), "A second check: Einstein's constraint", with
     the 13% / 82% / 10⁻¹⁰ figures and the one-paragraph "light is the fastest ball" explanation in plain words.
  2. Make "What Comes From Outside" its own Part before the Conclusion (for example "Part 7 – What the Flow Needs"),
     or an appendix, and leave the Conclusion to summarise it in a paragraph. The step-by-step page can stay where it
     is: it is a true summary once F2 and F13 are dealt with.

### F6. Part 4's first model uses a flow Part 3 did not build — major, confidence medium

- **Where:** `docs/part4/each-body-in-the-others-flow.md:7-10, 19-22`.
- **What is wrong:** "this page goes back to… the flow of Carrying the Flow, where each body carries its own one-body
  flow with it at its velocity, and the others' flows are added where they reach." Carrying the Flow
  (`part3/carrying-the-flow.md`) has two flows: one body carrying its space, and the turning flow, a potential flow
  built in the turning frame. It has no flow in which several bodies' one-body flows are added. Adding flows was
  rejected in Part 2 (`part2/two-body-problem.md:61-65`). The page then quotes a Moon result for this flow
  ("$k = +0.47$, as for the turning flow") that appears on no Part 3 page. Appendix B describes the "carried flow"
  differently again: "each body's region has its own flow, the slope of its own potential"
  (`appendix-b/one-time-or-many.md:6-8`).
- **Why it matters:** the reader cannot tell which model failed the three binary tests, or why a sum of flows is
  allowed here when Part 2 ruled it out.
- **Fix:** two or three sentences on the Part 4 page saying exactly what the flow is (regions or sum; where the
  seams are), how it differs from Part 2's rejected sum and from the turning flow, and that the Moon figure is a new
  run (it is in `studies/lapse_moon.py`, model "carried, flat", per the page's footer). Or add it to Carrying the Flow
  as a named model so that Part 4 really does "go back" to it.
- **Confidence:** medium; from the wording only, without reading `engine/carried.py`.

### F7. Part 3: $J$ used before it is defined, and a detour through a discarded model — major for the gap, minor for the order

- **Where:** `docs/part3/carrying-the-flow.md:51-53, 60-62`; `docs/part3/curving-the-turning-flow.md:27-30`;
  `docs/part3/one-potential.md:59-71`.
- **What is wrong:**
  - Carrying the Flow introduces "one constant… called $J$ (Jacobi's constant)" and the next page uses
    "$u^2 = 2GM/r + 2J$". The equation that says what $J$ is, Bernoulli's with "$= \Phi + J$", comes on the third
    page. Consecutive pages each have a section called "Why: the constant…".
  - Part 2 ended with curved space as necessary. Part 3's first model drops it ("The turning flow passes [lunar
    ranging] without curving space", `carrying-the-flow.md:60-62`), the second page puts it back, and the third
    removes the constant that made the first page work: "The fix is to go back to Parts 1 and 2: $J = 0$"
    (`one-potential.md:77`). The order is the order of discovery. A reader asks at once why Part 2's model was not
    simply carried over.
- **Fix:** move the Bernoulli paragraph (`one-potential.md:59-68`) to Carrying the Flow, where $J$ first appears.
  Add one sentence there on why a non-zero constant is tempting and that Part 2's choice was zero. Fold Curving the
  Turning Flow (496 words of prose) into One Potential as its first section, "A first fix that isn't enough", so the
  discarded model takes one section and not a page.

### F8. Pacing against weight, across Parts — major

- **Where:** the table above.
- **What is wrong:** Part 1 is 14,000 words on physics the site itself says is known (Gullstrand–Painlevé, Hamilton
  and Lisle). Black Holes, Rotating Black Holes and White Holes are 5,700 words, more than all of Part 3 (4,600) or
  Part 4 (4,500). The three pages that carry the site's own claim are among the shortest for their weight: One
  Potential's account of the final flow is one paragraph (`one-potential.md:81-86`); Moving With Its Own Space gives
  the exact two-body result, the "argued, not computed" step and the eccentric check in 969 words of prose; Part 5 is
  one page.
- **Why it matters:** the reader's effort is spent where least is at stake, and the pages a referee would read first
  are the tersest.
- **Fix:** expand Part 3 (F2, F7), Part 5 (F4) and Moving With Its Own Space (give "Off circles" and the "argued"
  step their own sub-headed explanation with a diagram each). Trim Part 1: White Holes could move to Appendix B (the
  page says "nothing later depends on" it, `white-holes.md:4-5`), and "There and back again"
  (`black-holes.md:161-225`) could lose its third table.

### F9. Pages that don't end by setting up the next — minor (many places)

Parts 2–4 mostly use "Where we are / Where it stops", which works well. The gaps:

| Page | How it ends | Fix |
| --- | --- | --- |
| `part1/hypothesis.md` | a note on prior work | add a line: the Mechanics pages say how things move in the flow |
| `part1/mechanics/special-relativistic.md:54-56` | a player caption | add a line leading to The Four Clocks |
| `part1/mechanics/four-clocks.md:72-73` | points to Black Holes, five pages on | point to The Four Tests |
| each of the four test pages | "Test — passed", then a player | one line to the next test; Shapiro to Black Holes |
| `part1/black-holes.md`, `white-holes.md` | no forward line | one line each |
| `part2/curved-space.md:134-137` | "the next tests need them to [move]": hands off to Part 3 with two or three pages of Part 2 left | say what the next two pages do |
| `part2/deriving-curved-space.md`, `multiple-bodies.md` | a citation; a results paragraph | add a closing line |
| `part2/conclusion.md:58-60` | no link to Part 3 (Parts 1, 3 and 4 link forward) | link Dynamic Models |
| `part4/spinning-bodies.md:71-77` | lists what isn't run | add the hand-off to the Conclusion and Part 5 |
| `part5.md` | "What is left" | Part 6 is never announced: `part4/conclusion.md:54-56` mentions only Part 5 |
| `part6/index.md:141-145` | no link to the Conclusion | add one |

Also `part1/mechanics/index.md:46-52`: the "Approach" section, which says what Part 1 will do, sits in the middle of
the page after the postulates. Move it to the top, or to the Hypothesis page.

### F10. Multiple Bodies is thin and misplaced — minor

- **Where:** `docs/part2/multiple-bodies.md`, especially `:17-28` and `:64-68`.
- **What is wrong:** its only tests are Newtonian (three-body paths against Newton); `:67-68` says the curved-space
  tests "were run with two bodies". Its reader's note explaining "eikonal" and "Hamilton–Jacobi" comes four pages
  after those words are first used (`potential-flow.md:31`). It follows Curved Space's hand-off to Part 3.
- **Fix:** make it the last section of Potential Flow ("More than two bodies"), or move it directly after Potential
  Flow. Move the reader's note to `potential-flow.md:31`.

### F11. Part 2's scorecard introduces numbers the text never gave — minor

- **Where:** `docs/part2/conclusion.md:33-37`: "out by 74 m/s²", "0.54 m/s²", "1.07 m", "0.60 m", "6,400 µas",
  "760 µas" for the two rejected combinations.
- **What is wrong:** The Two Body Problem (`two-body-problem.md:59-67`) rejects both in words only. These six
  figures appear nowhere else on the site (grep).
- **Fix:** give The Two Body Problem a small table with these runs and name the study, so the scorecard only
  collects.

### F12. Symbols that change meaning or sign between pages — minor individually, major together for a reader skipping the maths

| Symbol | Uses | Where |
| --- | --- | --- |
| $\Phi$ | negative, $-GM/r_1 - GM/r_2$ | `part2/two-body-problem.md:20` |
| | positive, $\sum GM_k/d_k$ | `part2/deriving-curved-space.md:37`, `part3/one-potential.md:60` |
| | appears as $-\Phi$ on the right of Bernoulli | `part5.md:115` |
| | written $U$ instead | `conclusion/from-outside.md:48` |
| flow potential | $S$, with $\mathbf u = -\nabla S$ | Part 2 |
| | $\phi$, "$\mathbf u$ is its slope" | `part3/one-potential.md:61` |
| | $\phi$, with $\mathbf u = +\nabla\phi$ | `part5.md:115`, `from-outside.md:38`, `appendix-b/one-time-or-many.md:6` |
| $\eta$ | Nordtvedt's parameter | `part4/each-body-in-the-others-flow.md:74` |
| | $m_1m_2/M^2$ | `part4/moving-with-its-own-space.md:47`, the next page |
| $J$ | Jacobi's constant | Part 3 |
| | angular momentum | `part4/spinning-bodies.md:15-18` |
| $k$ | share of de Sitter's turn missing | Part 3 |
| | coefficient of the inspiral rate | `part5.md:148` |
| $M$ | a mass; then a length, $GM/c^2$ | `part4/spinning-bodies.md:38`; Part 1's rotating page uses $r_s$ for the same job |
| $\gamma$ | the metric of space | `part2/curved-space.md:40` |
| | PPN $\gamma$; Lorentz factor | `appendix-b/clocks.md:25`; `appendix-b/step-and-geodesic.md:27` |

**Fix:** pick one sign for $\Phi$ and one letter and sign for the flow's potential and say, where Part 3 switches
from $S$ to $\phi$, how they are related. Rename the mass ratio ($\nu$ is standard) and the Part 5 coefficient.
A notation table belongs in the Preface.

### F13. Duplication — minor

- **Gullstrand–Painlevé told six times, then "revealed".** `part1/hypothesis.md:49-52`, `tests/shapiro.md:62-65`,
  `black-holes.md:67-69` and `:229-232`, `rotating-black-holes.md:15-17`, then `part1/conclusion.md:33`: "The reason
  is that we have rediscovered Gullstrand–Painlevé coordinates", then `part2/two-body-problem.md:7-8`. Fix: reword
  the Conclusion as a reminder ("As the Hypothesis page said at the outset…"), or hold the identification back until
  then.
- **"Faster than $c$ like distant galaxies."** `special-relativistic.md:10-12` and `black-holes.md:83-85`. Keep one,
  refer back from the other.
- **Step 4.2 in the step-by-step page.** `conclusion/step-by-step.md:92-105` repeats Spinning Bodies' table
  (`part4/spinning-bodies.md:40-45`) and names the study file; no other step has a table. It reads as left from before
  Spinning Bodies had a page. Cut to three lines like the other steps.
- **Part boundaries.** Each Part's "What is left" and the next Part's "Where we are" say the same thing, in places in
  the same words: "the paths are the answer, not the question" at `part3/conclusion.md:50-51` and
  `part4/bodies-moved-by-the-flow.md:11`. Acceptable on a website where readers arrive mid-way; trim one side.
- **Each Body in the Others' Flow (Part 4) and Each Body Separately (Appendix B).** Same lesson and the same centre
  accelerations (0.17 and 0.07 m/s², `each-body-in-the-others-flow.md:59-60`, `each-body-separately.md:30-31`). The
  Part 4 page should say in a line how its model differs from the appendix's "split model".
- **"That isn't a guess."** `part2/curved-space.md:53`, `part2/conclusion.md:21`, `part3/one-potential.md:81`.
- **Lunar laser ranging explained twice.** `part2/curved-space.md:8-11`, `part3/one-potential.md:12-13`.
- Deliberate and fine: the fall table shared by Black Holes and White Holes; the scorecards.

### F14. Main text against appendices — summary of the split

**In Appendix B or the Conclusion, but the main argument needs it:**

| Item | Where it is | Where it is needed | Finding |
| --- | --- | --- | --- |
| The step is the true path only without swirl; the simulator steps on momentum | Appendix B, The Step and the Geodesic | Part 1, Special Relativistic | F1 |
| The list of the flow's corrections (step 3.3) | Conclusion, Step by Step | Part 3, One Potential | F2 |
| Einstein's constraint as the source and check of curved space | Conclusion, both sub-pages | Part 2, Curved Space | F5 |
| Why flat flows pass Newton and fail next ("light is the fastest ball") | Conclusion, What Comes From Outside | Part 2 | F5 |
| Why not let the constant differ from body to body (swirl) | Appendix B, Flows With Curl | one line and a link in `part3/one-potential.md` after `:71`; today only Spinning Bodies links to it | minor |

Only three links run from the main text into Appendix B (`seams.md:236`, `spinning-bodies.md:68`, `:69`). Clocks,
Each Body Separately and Two Checks are reachable only from the nav. Each should be linked from the page it
branches off (Curved Space or Deriving Curved Space; Each Body in the Others' Flow; Potential Flow).

**In the main text, but a digression:**

| Item | Where | Suggestion |
| --- | --- | --- |
| Seams: moving the seam, per-step energy, without the rule, other boundaries, other frames | `part2/seams.md:57-85, 135-270` | Appendix B (F3) |
| White Holes | `part1/white-holes.md` | Appendix B, or keep with its "aside" note; it is good for the intended reader, so this is optional |
| The first, failed Mercury simulation | `part1/tests/precession.md:19-21` | cut or Appendix A |
| Curving the Turning Flow | `part3/curving-the-turning-flow.md` | a section of One Potential (F7) |

**Rightly placed:** Deriving Curved Space (marked skippable, and the result is restated on Curved Space); Rotating
Black Holes (Part 4 needs it); Appendix A; Appendix C; Clocks, One Time or Many and Two Checks as rabbit holes.

One caution on Two Checks (`appendix-b/two-checks.md:13-20`): it scores the potential flow 9 out of 10 on "the flow
against $g$" and the turning flow 4, where the main text says the potential flow falls at "exactly Newton's $g$"
(`part2/potential-flow.md:28`) and the turning flow passes Newton's $g$ (`part3/carrying-the-flow.md:57`). I did not
check the study; flagged for Area 4.

### F15. Appendix A's page-to-study table is out of step with the pages — minor

- **Where:** `docs/appendix-a/models.md:121-136`.
- **What is wrong:** no rows for Seams, Spinning Bodies or the Conclusion pages' studies; Part 5 is listed before the
  Part 4 pages; Part 5's row names `grav_wave.py`, `grav_wave_across.py`, `binary_waves.py`, `binary_outgoing.py`
  where the page's own footer (`part5.md:189-190`) names `binary_waves.py`, `grav_wave_curved.py`, `wave_source.py`,
  `flow_reaction.py`, `binary_inspiral.py`. The Models tables above it have no row for the spinning body's swirl.
  `:19` calls the Part 1 page "Newtonian Gravity"; its title is "Newtonian".
- **Fix:** regenerate the table from each page's "The code:" line.

### F16. Part 6's position — minor

- **Where:** `docs/part6/index.md`; `docs/conclusion/step-by-step.md:115-118`.
- **What is wrong:** Part 6 uses only Part 1 (one body's flow, clock 3). It comes after the hardest material on the
  site and nothing announces it. The step-by-step page has to add "And Part 6… add[s] nothing to the model".
- **Fix:** either say so in its first paragraph ("this Part needs only Part 1") and announce it at the end of Part 5,
  or move it to follow Black Holes in Part 1, where a reader with school physics would enjoy it most. I would keep it
  last as a coda and add the two sentences.

---

## Order of Parts and pages: overall judgment

- **The order of Parts is right:** one body; bodies at rest; bodies on given paths; bodies moving each other; waves;
  a coda. Each Part's opening and Conclusion (Parts 1–4) say where the reader is, and the "test the last model
  fails, new model, tests it passes" pattern from Part 2 on is the site's best structural feature.
- **Inside Part 1** the order works. Rotating Black Holes before White Holes is slightly odd (White Holes continues
  Black Holes' fall directly); swapping them would let Rotating Black Holes lead into the Conclusion's "with a twist
  added".
- **Inside Part 2** the proposed order is: The Two Body Problem, Hollow Sphere, Potential Flow (with Multiple Bodies
  folded in), Curved Space, Deriving Curved Space, Seams (shortened), Conclusion.
- **Inside Part 3:** Dynamic Models, Carrying the Flow (with Bernoulli's equation), One Potential (with the turning
  flow's curved fix as a section, and the corrections stated), optionally Deriving One Potential, Conclusion.
- **Inside Part 4** the order works.

---

## What the four unwritten pages need to cover

**Synopsis (`docs/index.md`).**
- The claim in one paragraph with its limits attached: one body exact; several bodies to the first order beyond
  Newton, in the time of free-falling clocks; leading-order radiation; in a plane.
- "A picture of general relativity, not a new theory", said once here so that Part 1's Conclusion need not stage it.
- The final model in five or six lines (a cut of the step-by-step table).
- What was run, what was worked out exactly, and what is argued (Part 4's centre and Nordtvedt rows; eccentric
  binaries).
- What is new, from Prior Work: mainly the catalogue of rules that fail, and the many-body flow.
- A reading map: the main line; what can be skipped (Newtonian's maths, White Holes, Deriving Curved Space, the detail
  of Seams, the appendices); that Part 6 needs only Part 1.

**Preface (`docs/preface.md`).**
- Who it is for and what it assumes (school physics; equations can be skipped).
- How the argument proceeds: a test, a failure, a fix, a scorecard; and that general relativity is used as the
  referee throughout.
- How to read a player and a scorecard; what "exact general relativity", "first order beyond Newton", "the flow's
  time" and "argued" mean on these pages.
- A notation table ($\mathbf u$, $\mathbf v$, $\mathbf w$, $r_s$, the sign of $\Phi$, $S$ and $\phi$), which F12
  shows is needed.
- How the work was made and checked (simulation; this review), and where the code is.

**Conclusion introduction (`docs/conclusion/index.md`).**
- Answer the question Part 1's Conclusion asks (`part1/conclusion.md:45-46`): is this a complete alternative view?
- One scorecard across all Parts, with run / worked out exactly / argued / not run kept distinct.
- One list of what is left, gathered from `part4/conclusion.md:46-56`, `part4/spinning-bodies.md:71-77`,
  `part5.md:177-187` and `step-by-step.md:120-126`, which today are four separate lists.
- What the picture gives, and where it gives way: seams as bookkeeping, space not conserved
  (`seams.md:287-290`), so "space flows" is a faithful description and not a substance.
- Where Part 6 fits.
- A sentence introducing each sub-page; if What Comes From Outside stays here, say that it contains new checks and
  define "the ball law" before the reader arrives.

**Appendix B introduction (`docs/appendix-b/index.md`).**
- What makes something a rabbit hole when the main text also keeps failed models: these did not lead to the next
  step.
- A table: each page, the main-text page it branches from, the Part during which it was tried, and its lesson.
- The old model names that appear only here ("the split model", "the carried flow") and how they relate to the
  main text's names (F6, F13).
- A warning that the pages use more mathematics than the main text (PPN parameters, Crocco's and Frobenius's
  theorems), and that The Step and the Geodesic, if it stays here after F1, is the one page a careful reader of
  Part 1 should read.
