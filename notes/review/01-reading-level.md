# Area 1: Reading level

**How this was checked.** Every in-scope page in the nav was read in full, except `appendix-a/viewers.md`,
`appendix-a/results.md`, `appendix-a/formats.md` and `appendix-c/references.md`, which were skimmed (the opening
sections of each, plus a term search). First uses of terms were found with a search in nav order
(`notes/review/scratch/area1/first_use.sh`). Everything here is by reading: no study was rerun and the site was not
built, so nothing is said about how the players or rendered maths look.

**The reader assumed** is the brief's: school physics, the ideas of general relativity but not its mathematics, and
someone who skips equations.

## Top findings

1. **Major. Part 5 is written for a physicist, not for the site's reader.** `docs/part5.md` (whole page). It has no
   reader's note, nine displayed equations with almost no words, and about twenty unexplained terms (TT, strain,
   quadrupole, octupole, $K_{ij}$, $D_i$, trace-free, Burke–Thorne, Peters' rate, $x$). A reader who skips the
   equations cannot follow sections 2 to 4. It also switches from "general relativity" to "GR" and carries a draft
   leftover ("to be written up", line 51).
2. **Major. The "small corrections" of step 3.3 are never explained in the main text.**
   `docs/part3/one-potential.md:85` introduces them in one clause. Part 4 then depends on one of them by name
   ("each body's potential carried at its velocity", `docs/part4/moving-with-its-own-space.md:53,69`) as if it had
   been introduced. The only description is in the Conclusion (`docs/conclusion/step-by-step.md:79-83`).
3. **Major. The symbols change meaning and sign between pages.** The potential is negative on
   `part2/two-body-problem.md:20`, positive on `part2/deriving-curved-space.md:37` and `part3/one-potential.md:60`,
   negative again in `part5.md:115`, and called $U$ in `conclusion/from-outside.md:48`. The flow is $-\nabla S$ in
   Part 2 and $+\nabla\phi$ from Part 3 on. $t$ is the flow's time in Part 1 and general relativity's time in
   `part2/seams.md:103`. $\eta$, $\gamma$, $J$, $k$, $N$, $M$ and $a$ each have two or three meanings (table below).
4. **Major. The Seams page uses $T = t + S/c^2$ before it is explained.** `docs/part2/seams.md:103` and `:192`. The
   explanation is two pages later, on a page the reader is told they can skip
   (`docs/part2/deriving-curved-space.md:45-46`). Seams' last three sections rest on it.
5. **Major. "What Comes From Outside" is the hardest page on the site and sits in the Conclusion with no warning.**
   `docs/conclusion/from-outside.md:36-66` and `:98-121` use Ricci and Einstein tensor components, the Hamiltonian
   and momentum constraints, Frobenius's and Kelvin's theorems, harmonic coordinates and $g_{0i}$, none explained.
6. **Major. "Order" is used in three senses and never defined.** "First order beyond Newton" (the physics), "the
   step is second order" (the arithmetic) and "to first order in $h$ / $G$ / $u/c$" (an approximation) all appear,
   sometimes on one page (`docs/part2/curved-space.md:127`, `docs/part1/tests/bending.md:52`). No page says what a
   post-Newtonian order is, in terms of size.
7. **Minor to major. Jargon before its explanation:** eikonal and Hamilton–Jacobi (`part2/potential-flow.md:31`,
   explained `part2/multiple-bodies.md:21-24`); Hamiltonian and momentum constraint (`part4/spinning-bodies.md:28`,
   `part5.md:51`, never explained in the main text); Thomas precession (`part1/mechanics/special-relativistic.md:48`,
   never explained); the $\oplus$ sign (`special-relativistic.md:33`, formula first shown at
   `part1/mechanics/four-clocks.md:51`). Full table below.

**Not done:** the four skimmed pages above were not graded line by line; rendered pages, diagrams and players were
not looked at (Area 2); no claim was checked for truth (Area 4). One possible contradiction noticed in passing is
recorded under "For other areas" at the end, unverified.

## Grades, page by page

"About right" means the intended reader can follow the argument, skipping equations. "Too hard" means they cannot
without help. Nothing was graded "too easy".

### Part 1

| Page | Grade | Note |
| --- | --- | --- |
| `part1/hypothesis.md` | About right | $r_s$ used at line 31 before it is defined; "fungible" (line 8) |
| `part1/mechanics/index.md` | About right | A model of the right level: ants, tablecloth, river |
| `part1/mechanics/newtonian.md` | About right | Vector calculus is flagged by the reader's note and can be skipped |
| `part1/mechanics/special-relativistic.md` | About right, two hard spots | $\oplus$ undefined; Thomas precession named and not explained |
| `part1/mechanics/four-clocks.md` | About right | The best-pitched page on the site |
| `part1/tests/index.md` | About right | |
| `part1/tests/redshift.md` | About right | |
| `part1/tests/bending.md` | About right, one hard spot | The impact-parameter "subtlety", lines 34-37 |
| `part1/tests/precession.md` | About right | "apsides" (line 71) unexplained |
| `part1/tests/shapiro.md` | About right, one hard spot | The coordinate paragraph, lines 44-47 |
| `part1/black-holes.md` | About right | Long, but each step is in words |
| `part1/rotating-black-holes.md` | About right, one hard paragraph | Lines 35-42: "sheared", "flat in a subtler sense" |
| `part1/white-holes.md` | About right | |
| `part1/conclusion.md` | About right | |

### Part 2

| Page | Grade | Note |
| --- | --- | --- |
| `part2/two-body-problem.md` | About right | |
| `part2/hollow-sphere.md` | About right | Tables carry nine decimal places where three would do |
| `part2/potential-flow.md` | About right | One unexplained aside (eikonal, line 31) |
| `part2/seams.md` | Too hard from "What makes a seam" on | The reader's note warns of it, but the difficulty is partly from terms not yet introduced |
| `part2/curved-space.md` | About right | The metric is explained well in words (lines 43-51) |
| `part2/deriving-curved-space.md` | Too hard, and says so | Skippable as flagged; $ds^2$ itself is never said in words |
| `part2/multiple-bodies.md` | About right | |
| `part2/conclusion.md` | About right | |

### Part 3

| Page | Grade | Note |
| --- | --- | --- |
| `part3/dynamic-models.md` | About right | |
| `part3/carrying-the-flow.md` | About right | Jacobi's constant explained on first use |
| `part3/curving-the-turning-flow.md` | About right, one hard spot | Lines 27-30 |
| `part3/one-potential.md` | About right for the tests, too hard for the method and the fix | The fit (lines 17-27), Bernoulli (59-71), the unnamed corrections (85) |
| `part3/conclusion.md` | About right | |

### Part 4

| Page | Grade | Note |
| --- | --- | --- |
| `part4/bodies-moved-by-the-flow.md` | About right | |
| `part4/each-body-in-the-others-flow.md` | About right | |
| `part4/moving-with-its-own-space.md` | Too hard in the middle | Lines 57-73; Hadamard itself is handled well in the reader's note |
| `part4/spinning-bodies.md` | About right, two hard spots | Lines 27-28 and 66-69 |
| `part4/conclusion.md` | About right | |

### Parts 5 and 6, the Conclusion

| Page | Grade | Note |
| --- | --- | --- |
| `part5.md` | Too hard | See finding 1 |
| `part6/index.md` | About right | Equations each have a sentence; $k_B$ and $\hbar$ are not named |
| `conclusion/step-by-step.md` | About right as a summary, with unexplained terms | Hamiltonian constraint, momentum constraint, Raychaudhuri first appear here |
| `conclusion/from-outside.md` | Too hard | See finding 5. "The ball law" section (lines 11-34) is about right |

### Appendices

| Page | Grade | Note |
| --- | --- | --- |
| `appendix-a/index.md` | About right for its stated reader (someone running the code) | |
| `appendix-a/simulator.md` | Too hard for the brief's reader, right for a programmer | Hamilton's equations, lapse, 3+1 used without gloss; acceptable if the page says who it is for |
| `appendix-a/models.md` | Same | A reference table |
| `appendix-a/viewers.md`, `results.md`, `formats.md` | Skimmed: reference pages, plain | |
| `appendix-b/clocks.md` | Too hard | PPN parameters unexplained; "lapse" glossed only as "the clocks, the lapse" |
| `appendix-b/each-body-separately.md` | A little hard | "operator splitting", "Lorentz-boosted", "cross terms" |
| `appendix-b/two-checks.md` | About right | |
| `appendix-b/flows-with-curl.md` | Too hard | Crocco's theorem, vorticity, $B$, $\mathbf w_m$ all undefined |
| `appendix-b/one-time-or-many.md` | A little hard | The equation at line 12 has no words |
| `appendix-b/step-and-geodesic.md` | About right until line 24 | "only when $\nabla\mathbf u$ is symmetric" |
| `appendix-c/index.md` | About right | |
| `appendix-c/references.md` | Skimmed: annotations are plain, with some formulas | |
| `appendix-c/prior-work.md` | Table too hard; "What looks new" and "In short" about right | "slicing", "unit lapse", "gauge", "caustics", "conformally flat", "ADM" unexplained |

## Findings

### F1. Part 5 loses the intended reader (major)

- **Where:** `docs/part5.md`, whole page; worst at lines 18-30, 40-66, 70-106, 110-125, 144-148, 179-185.
- **What is wrong:** the page drops the site's method (a test, a picture, an equation with a sentence) and reads as
  notes for a relativist. Examples:
  - line 19: "Measuring distances properly rather than in GR's usual (TT) coordinates": TT is not expanded until
    line 82, and "strain $h$" is never defined.
  - lines 23-24, 43, 56: three metrics with no sentence saying what each term does.
  - line 75: $\partial\gamma_{ij}/\partial t = -2K_{ij} - (D_iu_j + D_ju_i)$, with $D_i$ never defined.
  - line 79: "Einstein's constraints and part of the second equation. What is left – the trace-free part – is where
    waves live."
  - lines 94-104: "momentum flux", "the gravitational field's own stress", "quadrupole moment", "the octupole, at
    $v/c$".
  - line 111: the Burke–Thorne potential, "the fifth time derivative of the quadrupole".
  - line 129, 147-148: "Peters' rate", "Peters and Mathews", and $x$ with no definition.
  - line 142: "EIH", glossed only in passing at line 140.
  - line 51: "[to be written up](part2/curved-space.md)" is a draft leftover; the page it points to exists.
  - "GR" 14 times, where every other main-text page writes "general relativity" in prose.
- **Why it matters:** this is the page that carries the Hulse–Taylor result, one of the site's headline numbers. The
  reader who followed Parts 1 to 4 cannot follow how it was reached.
- **The fix:**
  - Add a reader's note saying which sections are mathematical and what the three results are in words.
  - Open each section with the plain statement that is now at its end (line 66, lines 105-106, lines 123-124).
  - Define strain in one sentence: the fraction by which a wave stretches a length, so $h = 10^{-6}$ stretches a
    metre by a micrometre.
  - Explain a quadrupole in words: how far the binary's mass is spread out, and in which directions; the wave comes
    from how fast that changes.
  - Move lines 70-106 (the derivation of the wave equation) to an appendix or a collapsed note, as Deriving Curved
    Space does for Part 2, keeping the two results: the flow drops out of the wave, and half the wave comes from the
    field between the bodies.
  - Say what Peters' rate is: general relativity's leading formula for how fast a binary's orbit shrinks.
  - Replace "GR" with "general relativity", and remove "to be written up".

### F2. Step 3.3's corrections are not explained where they enter (major)

- **Where:** `docs/part3/one-potential.md:84-86`; then `docs/part4/moving-with-its-own-space.md:53`, `:69-71`;
  `docs/part4/spinning-bodies.md:10-11`.
- **What is wrong:** One Potential says only "plus small corrections to the flow, of the first order beyond Newton,
  from the bodies' motion". Part 4 then says "Each body's potential carried at its velocity is one of the small
  corrections to the flow that Part 3 brought in". Part 3 never named it. The three corrections are listed only at
  `docs/conclusion/step-by-step.md:79-81`.
- **Why it matters:** the correction decides the Part 4 result (a third of the right turning without it) and is the
  whole of Spinning Bodies. The reader meets it as something they were supposed to know.
- **The fix:** add a short section to One Potential, "The corrections", with one sentence each, taken from
  step-by-step: the flow is slowed slightly; a correction that keeps clocks slowed only by their speed; each body's
  potential is carried at its velocity, so moving matter drags the flow a little along with it (the wording already
  at `spinning-bodies.md:11`). Say which the Moon needs and which it hardly does.

### F3. Symbols change sign and meaning between pages (major)

- **Where and what:**

| Symbol | Meaning 1 | Meaning 2 | Meaning 3 |
| --- | --- | --- | --- |
| $\Phi$ | negative potential, $-GM/r$: `part1/mechanics/index.md:70`, `part2/two-body-problem.md:20` | positive, $\sum GM/d$: `part2/deriving-curved-space.md:37`, `part3/one-potential.md:60`, `appendix-b/clocks.md:30` | negative again: `part5.md:115`; and written $U$ in `conclusion/from-outside.md:48` |
| the flow's potential | $S$, with $\mathbf u = -\nabla S$: `part2/potential-flow.md:25` | $\phi$, "its slope": `part3/one-potential.md:61` | $\phi$, with $\mathbf u = +\nabla\phi$: `part5.md:115`, `from-outside.md:38` |
| $t$ | the flow's time: `part1/mechanics/four-clocks.md:18` | general relativity's time, with the flow's time now $T$: `part2/seams.md:103`, `deriving-curved-space.md:46` | the flow's time again: `part3/one-potential.md:64` |
| $\eta$ | Nordtvedt's parameter: `part4/each-body-in-the-others-flow.md:74` | the mass ratio $m_1m_2/M^2$: `part4/moving-with-its-own-space.md:47` | both on one page: `moving-with-its-own-space.md:47` and `:111` |
| $\gamma$ | the metric of space: `part2/curved-space.md:40` | the PPN parameter: `appendix-b/clocks.md:25` | the Lorentz factor: `appendix-b/step-and-geodesic.md:27` |
| $J$ | Jacobi's constant: `part3/carrying-the-flow.md:52` | angular momentum: `part4/spinning-bodies.md:15` | |
| $k$ | the fraction of de Sitter's rate: `part3/one-potential.md:19` | a coefficient in the shrinking rate: `part5.md:148` | |
| $N$, $M$ | the lapse; total mass | coordinates along and across a wave: `part5.md:43` | $M$ as a length, $GM/c^2$: `part4/spinning-bodies.md:38` |

- **Why it matters:** a reader who does follow the equations will think Bernoulli's equation on
  `one-potential.md:64` contradicts the one on `part5.md:115`. A reader who doesn't will still meet $\eta = 0$ meaning
  "a light body" and "general relativity" in the same table.
- **The fix:** choose one sign for the potential (the positive $\Phi = \sum GM/d$ is the commoner later on) and one
  for the flow's potential, and state it once. Where $S$ becomes $\phi$, say so: "$\phi$ is Part 2's $S$ with the
  sign changed, now allowed to change with time". Rename the mass ratio (the literature's $\nu$) or Nordtvedt's
  parameter on the Part 4 pages. Call the wave's coordinates something other than $N$ and $M$.

### F4. Seams uses the flow's time $T = t + S/c^2$ before it is introduced (major)

- **Where:** `docs/part2/seams.md:103-104`, `:192-203`, `:305-307`.
- **What is wrong:** "The flow's time on each side is $T = t + S/c^2$, with that side's $S$". Nothing before this
  has said that $S$ has anything to do with time, or what $t$ now is (in Part 1, $t$ was the flow's time). The
  explanation is on `deriving-curved-space.md:45-46`, two pages later, behind a note that says "nothing later depends
  on following it".
- **Why it matters:** "What makes a seam" and "A fold in time", the page's conclusion, depend on it. The reader's
  note says this is the hardest page; this gap is avoidable difficulty.
- **The fix:** before line 103, add two or three sentences in words. Clocks falling with space, started together far
  away, disagree with clocks held still by an amount that grows the further they have fallen. $S/c^2$ is that
  amount: how far ahead a falling clock is of a held one at each place. So each body's family of falling clocks has
  its own time, from its own $S$. Then name the held clocks' time something other than $t$, or say plainly that $t$
  here is not Part 1's.
- Related, same page: `seams.md:18-20` relies on "the model *is* general relativity to the first order beyond
  Newton" from the next page. Consider moving Seams after Curved Space (an Area 3 question), or keep the forward
  reference and say what "first order beyond Newton" means there.

### F5. What Comes From Outside is pitched far above the rest (major)

- **Where:** `docs/conclusion/from-outside.md:36-66`, `:68-85` (table), `:98-121`.
- **What is wrong:** examples:
  - line 39: "The observers falling with the flow move along $n = \partial_t + \mathbf u\cdot\nabla$".
  - lines 43-46: "$R_{nn}$", "$R_{ni}$, its mixed part (the momentum constraint)", "$G_{nn}$, the Hamiltonian
    constraint ... $\tfrac12(K^2 - K_{ij}K_{ij})$".
  - line 53: "sees $R_{nn} + 2w^iR_{ni} + w^iw^jR_{ij}$".
  - line 74: "(Frobenius's theorem) ... (Kelvin's theorem)".
  - line 77: "the first integral of free fall ... $U$ isn't an input: it is the flow's head, and its Poisson
    equation is the ball law".
  - lines 101-103: "usual (harmonic) coordinates ... $g_{0i} = -4U_i$, and the potential $\psi$".
- **Why it matters:** it is one of two Conclusion pages, and it answers the question a lay reader most wants
  answered: how much of this is put in by hand. The plain answer (lines 7-9, 87-96) is good; the route to it is
  closed to them.
- **The fix:**
  - Add a reader's note: the first and last sections give the answer in words; the middle is for readers who know
    general relativity's equations.
  - In the "Step by step" table, lead each cell with the plain reason and put the theorem's name in brackets after
    it, as line 74 nearly does.
  - Give the three checks at lines 43-46 a words-only column: "balls falling with the flow shrink as the ball law
    says"; "a ball moving slowly through the flow sees no error"; "a ball moving fast sees an error unless space is
    curved".
  - Say what "boosted" means on first use (line 79): seen from a frame moving at a steady speed.
  - Move "A body's own field, moving and among others" (lines 98-121) to Appendix B, or mark it as the technical
    check.

### F6. "Order" has three meanings and none is defined (major)

- **Where:**
  - the arithmetic: `part1/mechanics/newtonian.md:123`, `:144-146`; `part1/tests/bending.md:52`;
    `part1/tests/precession.md:19-23`.
  - the physics: `part2/seams.md:19` (first use), `part2/curved-space.md:54` (first gloss, "first order beyond Newton
    (first post-Newtonian order)"), and about forty times after.
  - an approximation in a small quantity: `part2/seams.md:96` ("To the first order, this keeps..."),
    `part2/curved-space.md:92`, `part5.md:20`, `appendix-b/each-body-separately.md:3`.
  - collisions: `part2/curved-space.md:127` "What is left is second order" (the physics), three pages after
    "second-order steps" (the arithmetic).
- **What is wrong:** "first order beyond Newton" is given as a name. No page says what it measures.
- **Why it matters:** the site's central claim is "general relativity to the first order beyond Newton". The reader
  has to take the phrase on trust.
- **The fix:** on `curved-space.md:54`, add a short explanation. Newton's gravity is what general relativity gives
  when everything moves slowly and gravity is weak. The corrections come in steps, each smaller than the last by
  about $v^2/c^2$ (for the Earth round the Sun, one part in $10^8$). "The first order beyond Newton" is the first
  such step; physicists call it the first post-Newtonian order. For the arithmetic, write "the step's error falls as
  the step" and "as the step squared", which `precession.md:35-37` already does well, and drop "first-order" and
  "second-order" there.

### F7. Jargon used before it is explained

Each row is a term, its first use, and where (if anywhere) it is explained. Severity is minor unless marked.

| Term | First use | First explanation | Suggested fix |
| --- | --- | --- | --- |
| lapse | `part2/deriving-curved-space.md:20` (prose); earlier only in study file names | same line: "how fast clocks moving with the space tick" | Fine in the main text. `appendix-b/clocks.md:7` and `appendix-a/simulator.md:13` use it bare: gloss it there |
| eikonal; Hamilton–Jacobi | `part2/potential-flow.md:31` | `part2/multiple-bodies.md:21-24` | Move the parenthesis to the Multiple Bodies note, or link to it from line 31 |
| post-Newtonian | `part2/curved-space.md:54` | same line, as a name only | See F6 |
| Hadamard | `part4/moving-with-its-own-space.md:19` | same place, in a reader's note | Good as it stands. `part5.md:139` calls the same thing "the regular part of its own space": use the Part 4 wording |
| Bernoulli's equation | `part3/one-potential.md:67` | partly, lines 67-68 | **Major.** See F8 |
| Jacobi's constant | `part3/carrying-the-flow.md:52` | same line | Good. `curving-the-turning-flow.md:27-29` then says "the same constant" without the name; repeat "$J$, Jacobi's constant" |
| slicing | `part1/black-holes.md:40` ("Slice the same spacetime") | in context there | Fine. `appendix-c/prior-work.md` uses "slicing" nine times bare: add "a slicing is a choice of which events count as one moment" |
| geodesic | `part4/spinning-bodies.md:69` (in a link's title) | `appendix-b/step-and-geodesic.md:5` | Fine |
| Hamiltonian constraint | `part5.md:51` ("Einstein's constraint"); by name `conclusion/step-by-step.md:15` | never in words; nearest is `from-outside.md:64-65` | **Major.** Curved Space is where it belongs: one sentence that Einstein's equations include a condition on the shape of space at each moment, and this stretch is what satisfies it |
| momentum constraint | `part4/spinning-bodies.md:28` | never | Replace with words: "the part of Einstein's equations that ties the flow to moving matter" |
| Raychaudhuri's equation | `conclusion/step-by-step.md:19` | `from-outside.md:22`, briefly | In step-by-step, add "(the equation for how a ball of falling particles shrinks)" |
| Thomas precession (Wigner rotation) | `part1/mechanics/special-relativistic.md:48` | never | Add: "two boosts in different directions don't add up to a single boost: they leave a small rotation over" |
| $\oplus$ | `part1/mechanics/special-relativistic.md:33` | formula first shown at `part1/mechanics/four-clocks.md:51` | Give the one-dimensional formula $(a + b)/(1 + ab/c^2)$ under line 34 |
| $r_s$, Schwarzschild radius | `part1/hypothesis.md:31` | `part1/tests/redshift.md:13` | Define at first use |
| impact parameter | `part1/tests/bending.md:35` | never; $b$ is "closest approach" at line 9 and "passing the Sun's centre at" at line 21 | See F9 |
| metric | `part2/curved-space.md:43` | same line, well | Good |
| curl | `part1/mechanics/newtonian.md:65` | never; "swirl" is used from Part 2 on | At `potential-flow.md:16`, say "no swirl (what the Newtonian page called curl)" |
| boost | `part1/rotating-black-holes.md:21` | never | "a change of velocity, made by special relativity's rules" |
| the engine | `part2/seams.md:47` (prose) | Appendix A | Write "the simulation", as every earlier page does |
| calculator | `part1/tests/bending.md:11` | in context | Fine |
| the pipeline | `part3/one-potential.md:26` | never | "run the same way" (the wording at line 103) |
| the plane | `part3/one-potential.md:78` ("one potential over the whole plane") | `part5.md:186`: "The simulation works in a plane" | Say on the Mechanics page that every simulation is in two dimensions |
| gravitomagnetism | `part4/spinning-bodies.md:27` | in context | Fine |
| periastron | `part4/each-body-in-the-others-flow.md:26` | same line | Good |
| semi-latus rectum | `part4/moving-with-its-own-space.md:72` | never | Drop the name; "the orbit's size" is enough |
| eccentricity | `part1/tests/precession.md:53` | never | "how stretched the ellipse is: 0 for a circle" |
| EIH | `part5.md:142` | `part5.md:140`, in brackets | Spell it out |
| PPN, PPN $\gamma$ | `appendix-b/clocks.md:24` | never | One sentence on what the parameter measures |
| vorticity, Crocco's theorem | `appendix-b/flows-with-curl.md:8-10` | never | See F12 |
| Frobenius's, Kelvin's theorems | `conclusion/from-outside.md:74` | in the same sentence, in words | Good pattern: words first, name in brackets |

### F8. Bernoulli's equation arrives with too little said (major)

- **Where:** `docs/part3/one-potential.md:59-71`.
- **What is wrong:** "which is Bernoulli's equation for a flow with no swirl". A reader with school physics knows
  Bernoulli, if at all, as pressure falling where a fluid speeds up. The page doesn't say what
  $\partial\phi/\partial t$ is, why a changing flow needs it, or why a constant $J$ may be added. $\phi$ is new here
  (Part 2 used $S$), introduced as "the flow's potential ($\mathbf u$ is its slope)".
- **Why it matters:** this equation is the model from here on, and is what Part 5 puts the radiation reaction into.
- **The fix:** three sentences. In Part 2 the flow's speed at each place was set by the potential there. When the
  bodies move, the flow at a fixed place is also changing, and the first term is the rate of that change. Bernoulli's
  equation is the same rule a fluid's speed follows; the constant $J$ is the same everywhere, and choosing it is
  choosing how fast space moves far away.

### F9. Passages that lose the reader, with a suggested explanation

Major unless marked.

- **`part1/mechanics/special-relativistic.md:39-44`.** "entering the first moving region slows its local velocity
  slightly, and as it crosses further regions this becomes a rotation". Why a slowing becomes a turning isn't said.
  Suggest: the light can't go faster than $c$ through its space, so when the sideways flow adds to it, it has to give
  up some forward speed; region after region, its direction through space swings round.
- **`part1/tests/bending.md:34-37`** (minor). "light started off the axis where space is flowing in at $u$ has general
  relativity's impact parameter $b/(1 + u/c)$". Suggest moving it to a footnote that says: because space is already
  flowing where the light starts, the light is carried slightly inward, and passes the Sun 4.4 parts in $10^5$ closer
  than aimed; the comparison allows for that.
- **`part1/tests/shapiro.md:44-47`** (minor). "the formula's $R$ belongs to coordinates whose distances from the Sun
  are $GM/c^2$ less than the ones used here". Suggest: the formula and the simulation label distance from the Sun
  slightly differently, by 1.5 km; that shifts every delay by the same 19.7 µs and changes no difference between
  delays.
- **`part1/rotating-black-holes.md:35-42`** (minor). "it is sheared. The twist and the shear go together, each needing
  the other ... flat, but in a subtler sense". Suggest cutting to: space at one moment is no longer flat, but the
  river's effect on a fish still comes only from how its velocity and twist differ from place to place.
- **`part2/seams.md:96-99`** (minor). "Its energy is $\tfrac12|\mathbf v|^2 - \tfrac12|\mathbf u|^2$". Say first that
  this is kinetic energy plus potential energy, since $-\tfrac12u^2$ is the potential.
- **`part2/seams.md:192-203`.** "The rule must use the direction in which the two times differ, the direction of the
  flow's jump, which is across the curves where $S_0 - S_1$ is constant." Needs F4's explanation first, then a
  picture or an example: on a circle round one body, one family's clocks run ahead of the other's by different
  amounts at different points, so there is no single moment to hand across.
- **`part2/seams.md:207-219`.** "the simulation joins two: the model's flow round one body inside a boundary, and
  general relativity's own coordinates outside it". Say what that means: inside, time is kept by falling clocks;
  outside, by clocks held still; the test is whether light crossing from one to the other goes astray.
- **`part2/curved-space.md:84-86`** (minor). "General relativity's own +9.6 mm comes from the mirror being held at a
  fixed distance in these coordinates". Suggest: the 9.6 mm is a feature of how the test is set up, the same in every
  model, and only the difference from it counts.
- **`part2/curved-space.md:116-119`** (minor). "$\rho = 9.51\,r_s$ for $R = 10\,r_s$". Suggest saying first that in
  curved space a sphere's radius and its circumference no longer agree, and the shell's size is fixed by its
  circumference.
- **`part2/deriving-curved-space.md:14-18`** (minor, page is flagged). $ds^2$ is never put in words. Add: "$ds^2$ is
  the separation between two nearby events, which every observer agrees on; the formula says how to work it out from
  the differences in their time and place."
- **`part3/curving-the-turning-flow.md:27-30`.** "Round the Sun they leave it with no spin, so their energy is that
  constant, not zero". "No spin" means no angular momentum, and the step from there to $u^2 = 2GM/r + 2J$ is
  missing. Suggest: with $J$ below zero, a thing on one of these paths has less energy than one falling from rest far
  away, so it is moving slower than the escape speed at every distance, and runs out of speed two thirds of the way
  to the Earth.
- **`part3/one-potential.md:17-27`.** The fit. "its start is free, and its orbit is turned by a fraction $k$ ... also
  free"; "each model is run twice, with the speed of light as it is and a thousand times larger". Suggest a short
  numbered list: (1) run the model's Moon; (2) find the general-relativity Moon closest to it, allowed any starting
  point and any fraction $k$ of de Sitter's turn; (3) $k$ says how much turn the model is missing; (4) what still
  doesn't match is "left over". Then the $c$ × 1000 trick as a separate note: with light a thousand times faster,
  relativity all but vanishes, so the difference between the two runs is relativity's part alone.
- **`part4/moving-with-its-own-space.md:57-63`.** "What the first row computes is general relativity's first
  post-Newtonian spacetime, rearranged ... The change of time doesn't change the averaged motion, because the
  model's time runs at the same rate as general relativity's at each body ... That step is argued, not computed."
  This is the caveat on the page's main result and is the hardest paragraph on it. Suggest splitting it into: what
  was computed (general relativity's spacetime, with each body's own field averaged away); what links it to the
  model (the model is that spacetime with clocks set differently); why resetting clocks shouldn't change the orbit;
  and the plain statement that this last link is reasoned and not calculated.
- **`part4/moving-with-its-own-space.md:69-73`** (minor). The formula with $p$, "its semi-latus rectum". The
  table below it says the same in numbers; the formula could go.
- **`part4/spinning-bodies.md:27-28`.** "It is the same term in Einstein's equations as the moving potentials: the
  momentum constraint, with the body's angular momentum as its source." Suggest: "It comes from the same part of
  Einstein's equations as the moving potentials: the part that ties the flow to moving matter. Here the moving
  matter is the body's own, going round."
- **`part4/spinning-bodies.md:66-69`.** "Einstein's equations require the curl to have no curl of its own ... the
  simulator steps on the particle's momentum, which is the true path through the flow". Suggest moving both
  sentences to the appendix pages they cite, leaving: "This swirl is the one place the model's flow isn't free of
  swirl. It is allowed, and far too small to matter except close to a spinning body."

### F10. Deriving Curved Space is the model's key derivation and the reader is told to skip it (minor)

- **Where:** `docs/part2/deriving-curved-space.md:7-10`.
- **What is wrong:** the note is right that the page is mathematical. But three later pages lean on it
  (`part3/one-potential.md:81-85`, `part4/moving-with-its-own-space.md:58-60`, `part2/seams.md:103`), and its
  argument can be said in words.
- **The fix:** add a five-line "In words" section after the note: start from general relativity with clocks held
  still; reset every clock to agree with a clock that fell past it from far away; the resetting turns slowed clocks
  into moving space (the flow), and what can't be turned into flow is left as a stretch of space across it.

### F11. Tables that need a relativist to read (minor)

- `docs/conclusion/step-by-step.md:7-24`: the "Where it comes from" column introduces "Einstein's Hamiltonian
  constraint", "Einstein's momentum constraint and Raychaudhuri's equation", "the Burke–Thorne potential" with no
  gloss. The summary page is where a returning reader will look. Add a plain phrase before each name.
- `docs/appendix-c/prior-work.md:10-21`: the middle column is dense with unexplained terms ("unit lapse",
  "conformally flat", "gauges", "caustics", "dust with no vorticity"). The third column is plain. Acceptable for an
  appendix aimed at specialists if the page says so at the top; "What looks new" (lines 23-40) uses "slicing" and
  "zero-energy flow" and should not.

### F12. Appendix B pages with undefined symbols (minor)

- `docs/appendix-b/flows-with-curl.md:7-11`: $B$, $\boldsymbol\omega$, $\mathbf w_m$ and "Crocco's theorem" appear
  undefined in one sentence. Define $\boldsymbol\omega$ as the swirl (how fast the flow turns at a point), $B$ as
  Bernoulli's constant on one flow line, $\mathbf w_m$ as the matter's velocity through space.
- `docs/appendix-b/clocks.md:24-26`: "PPN $\gamma = 0$". Say that $\gamma$ here measures how much space is curved
  per unit of potential, 1 in general relativity, and is not the metric $\gamma$ of Curved Space.
- `docs/appendix-b/one-time-or-many.md:11-13`: the equation has no sentence. Suggest: the turn is how much the delay
  changes from one side of the beam to the other.
- `docs/appendix-b/step-and-geodesic.md:24-27`: "only when $\nabla\mathbf u$ is symmetric, which is what having no
  swirl means". Fine for an appendix, but $\gamma$ at line 27 is the Lorentz factor and is not said to be.

### F13. Small things (minor)

- `docs/part1/hypothesis.md:8`: "Is space fungible?" Suggest "Is one bit of space as good as another?"
- `docs/part1/tests/precession.md:71`: "for those apsides". Suggest "for those closest and furthest points".
- `docs/part6/index.md:28`: $k_B$ and $\hbar$ are not named. Add "($k_B$ is Boltzmann's constant, which turns a
  temperature into an energy, and $\hbar$ Planck's)".
- `docs/part3/carrying-the-flow.md:57`: "the accuracy of the flow's tables". The reader doesn't know the flow is
  stored as tables. Suggest "the accuracy the simulation stores the flow to".
- `docs/part2/hollow-sphere.md:125-129`: times to nine decimal places of a second. The argument needs three
  significant figures; the extra digits make the table hard to compare by eye.
- Units: "mas" and "µas" are used in tables (`part3/dynamic-models.md:56`, `part2/curved-space.md:101`) after being
  spelled out nearby. Fine, but a one-line units note on Dynamic Models would help, with a sense of size (a
  milliarcsecond is a coin seen from 4,000 km).

## Do the equations have words, and can a reader skip them?

| Pages | Equations explained in words? | Can a skipping reader follow? |
| --- | --- | --- |
| Part 1, all pages | Yes, except $\oplus$ (`special-relativistic.md:33`) and the vector identity at `newtonian.md:64-65`, which the note covers | Yes |
| Part 2, except Seams and Deriving | Yes; `curved-space.md:39-45` is the model for how to do it | Yes |
| `part2/seams.md` | Partly: lines 103, 255 and 288 have little | Up to "Without the rule", yes. After that, no (F4) |
| `part2/deriving-curved-space.md` | No, by design | No, and the page says so; an "In words" section would fix it (F10) |
| Part 3 | Partly: Bernoulli's equation (`one-potential.md:64`) is under-explained (F8) | Mostly; the fix on One Potential is thin without it |
| Part 4 | Yes for `moving-with-its-own-space.md:44` and `spinning-bodies.md:15`; no for the inline formulas at `each-body-in-the-others-flow.md:28` and `moving-with-its-own-space.md:72` | Yes, except lines 57-73 of Moving With Its Own Space |
| `part5.md` | No | Sections 1, 5 and 6 only |
| `part6/index.md` | Yes, every one | Yes |
| `conclusion/step-by-step.md` | Mostly | Yes |
| `conclusion/from-outside.md` | The ball law, yes; the rest, no | First and last sections only |
| Appendix B | Mixed (F12) | The "What it taught" paragraphs, yes |

## What the unwritten pages will need, for this reader

- **Synopsis and Preface:** say who the site is for and what is assumed; say that reader's notes mark the
  mathematical pages; give the one-paragraph meaning of "the first order beyond Newton" (F6); say the simulations are
  in two dimensions.
- **A short notation page or box:** $\mathbf u$, $\mathbf w$, $\mathbf v$, the potential and its sign, $S$ and
  $\phi$, the flow's time against general relativity's (F3).
- **Appendix B's introduction:** say these pages are harder and what each "What it taught" paragraph is for.

## For other areas (not verified here)

- **Possible contradiction, for Area 4 or 5. Confidence: moderate.**
  `docs/part1/mechanics/special-relativistic.md:39-50` presents light's path curving across regions of moving space
  as an effect of the mechanics ("the photon's path curves ... Thomas precession"). 
  `docs/appendix-b/step-and-geodesic.md:17-25` says that for this same flow the true path is different: "The
  geodesic keeps its velocity through space and is simply carried down with the space; the procedure turns it", with
  end velocities $(0.75c, -0.14c)$ against $(1.00c, -0.80c)$. If the appendix is right, the Part 1 page shows a
  result its own model does not give for that flow, and doesn't say so. I did not rerun either study.
- **For Area 3:** Seams comes before Curved Space but uses its result (`seams.md:18-20`) and Deriving's time
  (F4).
