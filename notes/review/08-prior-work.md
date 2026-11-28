# Area 8: Prior work

Reviewer: independent subagent, 2026-11-27. Subject: `docs/appendix-c/prior-work.md` (62 lines), read against
`docs/part2/deriving-curved-space.md`, `docs/part3/one-potential.md`, `docs/part4/moving-with-its-own-space.md`,
`docs/part4/spinning-bodies.md`, `docs/part5.md`, `docs/conclusion/step-by-step.md`, `docs/conclusion/from-outside.md`
and `docs/appendix-c/references.md`.

Method: reading, plus about 45 web searches and abstract/full-text fetches (search terms and arXiv identifiers only;
nothing from the repo was sent). No studies were rerun; this area needs none. Every literature item below is marked
**[V]** (I opened the abstract or text today), **[S]** (seen only in a search-result summary today) or **[M]** (cited
from memory, not opened today: check before putting on the site).

## Top findings

1. **Major. Step 4.2's one-body spacetime is already published, and the site does not cite it.** The inflow plus
   the swirl $2G\,\mathbf J\times\mathbf r/c^2r^3$, with unit lapse and flat space, is the "Painlevé–Gullstrand form
   of the Lense–Thirring spacetime" of Baines, Berry, Simpson and Visser (2020–21). The prior-work table has no row
   for step 4.2 at all. (F1)
2. **Major. The "potential flow through flat space" family is a known class of metrics, with the same constraint
   formulas the site derives.** Unit lapse, flat slices and an arbitrary (or gradient) flow is Natário's generic
   warp-drive line element; its Eulerian energy density $\propto K^2 - K_{ij}K^{ij}$ is the standard formula there,
   and the zero-vorticity (gradient-flow) subclass has its own papers. Visser (2005), Jaén and Molina (2013–16) and
   Nurowski–Schücking–Trautman (1999) study the same form as a bridge from Newton to Einstein. None is cited; "What
   isn't new" and the first "What looks new" bullet both need them. (F2, F3)
3. **Major (the good news for the central claim). I found no prior many-body first post-Newtonian metric in a
   Painlevé–Gullstrand-like (unit-lapse, free-fall) slicing.** The page's characterisation of Kopeikin–Xie is
   correct, checked against their text. So the two "formalism" claims of newness survive my search, with the caveats
   in F4. This is a negative result from a bounded search, not a proof.
4. **Major. One table entry overstates the literature and draws a wrong parallel.** "Kerr has no flat slicing at
   all, not even a conformally flat one ([review])": the linked paper is not a review, the no-go theorems carry
   assumptions, and the Kerr obstruction comes from spin, not from having more than one body, so it is not "the
   literature's form of what step 2.2 found". The nearer analogue is that superposed Kerr–Schild binary data violate
   the constraints. (F5)
5. **Minor to major. The page is incomplete against the model's own steps and against the fringe.** No rows for
   steps 3.1, 4.2 or Part 5's "a wave is a flow of space"; "What isn't new" omits four things the table itself calls
   known; and the "different flowing-space theory" section names only Cahill, when Kirkwood (1953–54), Martin
   (1998–2000), Czerniawski and Visser's heuristic are the items a reader will find first. Cahill's theory can also
   be distinguished much more sharply than the page does. (F6, F7, F8)

**Not done:** I did not read the full text of most papers (abstracts or targeted extracts only). I did not search
separately for the Burke–Thorne potential entered through Bernoulli's equation (the page says it didn't either), nor
for prior "catalogues of failing rules". I did not check the page's citations for bibliographic accuracy beyond what
is noted below (that is Area 7). Non-English and pre-1950 literature (Laschkarew 1926, Lemaître 1933, Trautman's
lectures) was not opened.

---

## The key question: is there already a many-body PN metric in a PG-like slicing?

**Answer from this search: none found.** What I checked, and why each is not it:

| Candidate | What it is | Why it is not the site's construction |
| --- | --- | --- |
| Xie & Kopeikin, arXiv:0905.2424 **[V, full text extract]** | Barycentric gauge family with constants $\nu$, $\lambda$; "$\nu=0$, $\lambda=2$ corresponds to the Gullstrand–Painlevé coordinates" | $\lambda$ is a *spatial* shift $x \to x - \lambda\,c^{-2}\sum GM_B\mathbf R_B/R_B$; $\nu$ shifts time only at $c^{-4}$. The slicing is the usual one; no $O(\sqrt{2GM/r})$ flow. The site's description (prior-work.md:16) is correct. |
| Standard PN gauge freedom (Will's PPN gauge; Damour–Soffel–Xu; Kopeikin–Vlasov gr-qc/0403068 **[S]**; Hohmann's gauge-invariant PPN, arXiv:1910.09245 **[S]**) | All gauges keep $g_{0i} = O(c^{-3})$, "the post-Newtonian character of the metric" | The site's $T = t + S/c^2$ with $\nabla S = O(v)$ gives $g_{0i} = O(c^{-1})$: two orders larger. It lies outside the class of gauges the PN literature tabulates. This is why no equivalent turns up there, and the page should say so (F4). |
| 3+1 PN: Asada, Shibata & Futamase, gr-qc/9606041 **[V, abstract]** | PN hydrodynamics to 2.5PN in the 3+1 formalism under conformal, maximal and harmonic slicing | Geodesic (unit-lapse) slicing is not one of the three. |
| ADM-TT many-body PN (Ohta et al.; Schäfer; Jaranowski–Schäfer **[M]**); Yunes & Tichy, gr-qc/0601046 **[V, abstract]** | PN binary metric in ADMTT coordinates, matched to perturbed Schwarzschild near each hole, then moved to coordinates "similar to Kerr–Schild near each black hole" | The PN lapse is not unity; horizon-penetrating only by a local transformation near each hole. Nearest thing to "a binary PN metric in infalling-type coordinates", but not a free-fall slicing. |
| Superposed Kerr–Schild binary data: Matzner, Huq & Shoemaker, gr-qc/9805023 **[V, abstract]**; Rácz arXiv:1605.01669 **[S]**; Combi et al. arXiv:2103.15707 **[S]** | Several moving holes built by superposing single-hole Kerr–Schild (ingoing, horizon-penetrating) fields | Kerr–Schild time is not PG time (lapse not 1), and the superposition is a starting guess that violates the constraints until they are solved. Close cousin of the site's "flows added as vectors". |
| Matarrese & Terranova, astro-ph/9511093 **[V, abstract]** | PN dynamics of irrotational dust, synchronous and comoving coordinates | As the page says: same family of slicing, comoving coordinates, cosmology. Verified. |
| Bini, Geralico & Jantzen, arXiv:1408.5259 (Gen. Rel. Grav. 44, 603 (2012)) **[V, abstract]** | Unit-lapse slicing from a separable geodesic action, stationary spacetimes | As the page says. Verified. |
| Projectable Hořava–Lifshitz gravity (lapse a function of time only): Lin, Mukohyama, Wang & Zhu, arXiv:1310.6666 **[V, first two-thirds only]**; Tang & Chen arXiv:0909.4127 **[S]** | A theory in which unit lapse is forced, so PG is the natural form of its static solutions | The PN analysis I could read used the standard orders ($h_{0j} = O(3)$, $\gamma_{00} = -1 + 2U$). **Unverified:** I could not read their projectable-case section (VI); someone should, because a PN expansion with $N = N(t)$ is the likeliest place for an equivalent of step 3.3 to be hiding. Confidence that it is not there: moderate. |
| Ergen, Hamamcı & Van den Bleeken, arXiv:2002.02688 (EPJC 80, 563 (2020)) **[V, extract]** | $1/c$ expansion of GR keeping odd powers; a vector potential at leading order | Not PG, not many-body; their vector potential is one order *larger* than the site's flow. Related in spirit only. Not worth citing. |
| Baines, arXiv:2104.10332 **[V, abstract]**; Baines et al. "Unit-lapse versions of the Kerr spacetime" **[M]** | Catalogue of unit-lapse forms of known exact spacetimes | Single stationary bodies only, as far as the abstract shows. |
| Hamilton & Lisle, gr-qc/0411060 **[V, text]** | River model | Explicitly limited: "We have shown that the river model works for any stationary black hole"; "a special property of stationary black holes". Nothing on several bodies. |

Two searches aimed straight at the question ("post-Newtonian" with "Painlevé–Gullstrand", "unit lapse", "geodesic
slicing", "free-fall gauge", N-body, binary) returned nothing closer than the above.

---

## Findings

### F1. Step 4.2's spacetime is the Painlevé–Gullstrand form of Lense–Thirring; not cited, and no table row
- **Where:** `docs/appendix-c/prior-work.md:10–21` (no row for step 4.2); `docs/part4/spinning-bodies.md:12–24`;
  `docs/conclusion/step-by-step.md` §4.2; `docs/appendix-c/references.md` (absent).
- **What is wrong:** Spinning Bodies presents "$\mathbf u = -\sqrt{2GM/r}\,\hat{\mathbf r} + 2G\,\mathbf J\times\mathbf
  r/c^2r^3$ ... Clocks are slowed only by their speed through space, and space is flat" as the model's own
  construction. That line element is exactly the one in J. Baines, T. Berry, A. Simpson and M. Visser,
  "Painlevé–Gullstrand form of the Lense–Thirring spacetime", arXiv:2006.14258 **[V, abstract]** (published in
  *Universe* 7, 105 (2021) **[M]**): "unit-lapse Painlevé–Gullstrand variant of the Lense–Thirring spacetime", flat
  slices, angular velocity of the flow $2J/r^3$. The same group studied its geodesics: "Geodesics for the
  Painlevé–Gullstrand form of Lense–Thirring spacetime" **[M]** and "Constant-r geodesics in the Painlevé–Gullstrand
  form of Lense–Thirring spacetime", arXiv:2202.09010 **[S]**.
- **Why it matters:** it is the closest single match between any step of the model and a published metric, and a
  relativist will recognise it at once. It also bears on Area 5: those authors stress the metric is *not* an exact
  vacuum solution and only approaches Kerr at large distance, which is the right frame for the "Model / exact Kerr =
  0.9997" entry.
- **Fix:** add a table row: *"A spinning body as a swirl in the flow, flat space, unit lapse (step 4.2)" | "Baines,
  Berry, Simpson and Visser, Painlevé–Gullstrand form of the Lense–Thirring spacetime (arXiv:2006.14258): exactly
  this metric for one body, and its orbits" | "Known for one body. Reaching it from the many-body model's moving
  potentials, and comparing its spin-odd precession with exact Kerr, is this site's."* Cite it in Spinning Bodies
  where the swirl is introduced, and add it to References under "Rotating holes".
- **Severity:** major (missing citation for a key construction). **Confidence:** high that the metrics coincide (the
  swirl's angular velocity and the abstract's description match); I did not open the full text to compare signs and
  factors term by term.

### F2. Unit lapse + flat space + arbitrary flow is a known class; the constraint formulas of "What flat space gets right" are its standard results
- **Where:** `prior-work.md:14, 17, 25–28, 44–47`; `docs/conclusion/from-outside.md:35–66`.
- **What is wrong:** the page treats "a flow through flat space with clocks keeping the flow's time" as known only
  for one body, stationary separable spacetimes and dust. But $ds^2 = -c^2dt^2 + |d\mathbf x - \mathbf u\,dt|^2$ for
  a *general* $\mathbf u(t,\mathbf x)$ is a studied class:
  - J. Natário, "Warp drive with zero expansion", *Class. Quantum Grav.* 19, 1157 (2002), arXiv:gr-qc/0110086
    **[S]**: Cauchy surfaces with flat induced metric, unit lapse, any vector field $\mathbf X$; expansion
    $\theta = \nabla\cdot\mathbf X$; flat spacetime where $\mathbf X$ is a Euclidean Killing field (the site's
    "a steady motion is only a change of frame", step 3.1).
  - The Eulerian energy density of this class is $(K^2 - K_{ij}K^{ij})/16\pi G$: the same expression as
    from-outside.md's "$G_{nn}$ ... exactly $\tfrac12(K^2 - K_{ij}K_{ij})$". The gradient-flow ("zero-vorticity")
    subclass, for which the momentum density vanishes (the site's "$R_{ni}$ ... exactly 0"), is the subject of E. W.
    Lentz, arXiv:2006.07125 **[V, abstract only; metric form from memory]** and S. D. B. Fell and L. Heisenberg,
    arXiv:2104.06488 **[V, abstract: "decomposition of the Eulerian energy"]**; J. Santiago, S. Schuster and M.
    Visser, "Generic warp drives violate the null energy condition", arXiv:2105.03079 **[S]** treats the generic
    class.
  - In analogue gravity the same form is the acoustic metric; S. Liberati, S. Schuster, G. Tricella and M. Visser,
    "Vorticity in analogue spacetimes", *Phys. Rev. D* 99, 044025 (2019), arXiv:1802.04785 **[S]** discusses what
    irrotational flows can and cannot represent; C. Barceló, S. Liberati and M. Visser, "Analogue gravity", *Living
    Rev. Relativity* 14, 3 (2011), arXiv:gr-qc/0505065 **[M]** is the review.
- **Why it matters:** "What looks new" bullet 1 says "The mathematics is standard; this use of it seems not to be".
  That stays fair, but the reader should be told the metric family and its constraint algebra are in print, so that
  the claim of newness rests where it should: on the zero-energy Bernoulli/eikonal *solution for point masses with
  seams* and its tests, not on the form or on $G_{nn}$.
- **Fix:** add a row: *"Any flow through flat space with clocks keeping the flow's time (steps 2.1, 3.1, 3.2), and
  what Einstein's constraints make of it" | "Natário's generic warp-drive metric (gr-qc/0110086); the gradient-flow
  subclass (Lentz; Fell and Heisenberg); the acoustic metric (Barceló, Liberati and Visser's review)" | "The family
  and its constraint formulas are known. Solving it for gravitating point masses, and finding by test that flat
  space then fails at the first order beyond Newton, wasn't found."* Add to "What isn't new": "The flat, flowing
  form of a metric for an arbitrary flow, and its constraint equations." Cite Natário (or Santiago–Schuster–Visser)
  at from-outside.md's table.
- **Severity:** major. **Confidence:** high on Natário's class and the energy-density formula (textbook 3+1); medium
  on the exact content of Lentz and Fell–Heisenberg (abstracts only today).

### F3. Newton-to-Einstein "velocity field" derivations in PG form are missing: Visser, Jaén–Molina, Nurowski–Schücking–Trautman, Czerniawski
- **Where:** `prior-work.md:12` (row for steps 1.1–1.2), `:44–47`, `:49–54`; also relevant to
  `docs/part1/hypothesis.md:50` and `docs/conclusion/from-outside.md`.
- **What is missing, and how close each is:**
  - **M. Visser, "Heuristic approach to the Schwarzschild geometry", *Int. J. Mod. Phys. D* 14, 2051 (2005),
    arXiv:gr-qc/0309072 [V, text].** Builds the PG metric from Newtonian gravity, local inertial frames and Galilean
    transformations: Part 1's argument (steps 1.1–1.2) almost exactly. Treats only spherical symmetry (general
    $\Phi(r)$, eq. 35); no several bodies. He says the result is "at best" a weak-field approximation in general,
    that exactness for Schwarzschild is apparently "a coincidence", and he cites critics of such derivations
    (Rindler 1968; Gruber et al. 1988, "impossibility proof"; Schiff 1960 on the other side). **Cite: yes**, in the
    row for steps 1.1–1.2 and in Part 1's hypothesis note. It also gives the site a mainstream source for the
    sentence that the one-body flat flow is special, which Part 2 then demonstrates by test.
  - **X. Jaén and A. Molina, "Rigid motions and generalized Newtonian gravitation", *Gen. Rel. Grav.* 45, 1531
    (2013), arXiv:1210.1137 [V, text]; "On the meaning of Painlevé–Gullstrand synchronization", arXiv:1505.01291
    (Gen. Rel. Grav., 2015–16) [V, abstract]; X. Jaén, "Rigid covariance, equivalence principle and Fermi rigid
    coordinates: gravitational waves", arXiv:1807.06344 [V, extract].** Newtonian gravity rewritten with a velocity
    field $\mathbf v_g$ in place of the potential ($\mathbf g = \nabla(v_g^2/2) + \partial_t\mathbf v_g$, a curl
    field $\boldsymbol\beta = -\nabla\times\mathbf v_g$), and the metric $ds^2 = -(c^2 - (\dot{\mathbf x} - \mathbf
    v_g)^2)dt^2$, i.e. the flat flowing form, whose $c\to\infty$ limit gives Newton "without ... weak field". Only a
    spherical example is worked; no several bodies, no post-Newtonian test. The 2015 paper identifies the potential
    with the proper time of the geodesic velocity field (the site's "time is the action of free fall") and notes the
    form is not preserved by Newtonian gauge changes. The 2018 paper puts a plane gravitational wave into a related
    (more general, non-Euclidean) rigid form near a geodesic. **Closeness:** the nearest published *programme* to
    Parts 1–2: same form, same intent (GR as a velocity field), stops before many bodies. **Cite: yes**, in the rows
    for steps 1.1–1.2 and 2.1, and as the item to distinguish from in "What looks new" bullet 1.
  - **P. Nurowski, E. Schücking and A. Trautman, "Relativistic gravitational fields with close Newtonian analogs"
    (in *On Einstein's Path*, Springer, 1999) [S: known to me only through Visser's citation of it as "flat-spatial
    slice metrics with Newtonian analogues"].** Could not be opened. **Unverified;** someone should read it, since
    by title and Visser's description it is directly on the site's subject.
  - **J. Czerniawski, "What is wrong with Schwarzschild's coordinates?", *Concepts Phys.* 3, 307 (2006),
    arXiv:gr-qc/0201037 [V, abstract].** Derives Schwarzschild from Newton's law of free fall and the equivalence
    principle; PG coordinates as the distant observer's view. One body only. Cite alongside Visser, optional.
  - **K. Martel and E. Poisson, "Regular coordinate systems for Schwarzschild and other spherical spacetimes", *Am.
    J. Phys.* 69, 476 (2001), arXiv:gr-qc/0001069 [S].** PG as one member of a family indexed by the infall energy
    ($p = 1/E^2$; $p=1$ is PG, $p\to0$ Eddington–Finkelstein). Relevant to the site's choice "from rest far away"
    (zero energy, $J = 0$ in One Potential): the one-body literature already has the other energies. **Cite: yes,
    briefly**, at steps 1.1–1.2; and it is the natural reference when One Potential argues for $J = 0$.
  - **C.-Y. Lin and C. Soo, "Generalized Painlevé–Gullstrand metrics", *Phys. Lett. B* 671, 493 (2009),
    arXiv:0810.2161 [V, abstract].** "spatially flat Painlevé–Gullstrand slicings cannot always be implemented"
    (Reissner–Nordström, Schwarzschild–AdS). Also V. Faraoni and G. Vachon, "When Painlevé–Gullstrand coordinates
    fail", arXiv:2006.10827 **[S]**. One-body obstructions to flat PG slicing: cite with F5.
- **Severity:** major for Visser and Jaén–Molina (the page's claim that it compares "each piece ... with the
  published work found" is weakest here); minor for the rest.

### F4. "What looks new", bullet by bullet
- **Bullet 1 (`:25–28`), "One free-falling flow for several moving bodies ... wasn't found".** Fair; my search
  agrees. Two edits: (a) the list of where the slicing *is* published ("one body, ... stationary spacetimes that
  separate, and ... cosmological dust") should add the general flat flowing form (F2) and Jaén–Molina (F3), or the
  bullet reads as if nothing between one body and this site exists; (b) "solved as one potential" is, for bodies at
  rest, the zero-energy Hamilton–Jacobi (eikonal) solution of Euler's two-centre problem, which is classical; the
  page should say the *Newtonian* solution is classical and the new step is reading it as a slicing of spacetime.
  References.md already says this; the prior-work page doesn't. Severity: minor.
- **Bullet 2 (`:29–32`), the many-body 1PN metric in free-fall time "New in presentation, if at all".** Fair and
  suitably hedged. "Kopeikin and Xie's gauge family ... turns out not to be one" is **correct**, verified against
  arXiv:0905.2424. Strengthen it with the reason no PN paper contains an equivalent: the change of time $T = t +
  S/c^2$ makes $g_{0i}$ of order $u/c$, where every tabulated post-Newtonian gauge keeps $g_{0i}$ at order $c^{-3}$;
  the free-fall time is outside the gauge class PN theory uses (and cosmologists who do use synchronous gauges warn
  against them for isolated systems: Kopeikin and Petrov, arXiv:1301.5706 **[S: from a search summary of the text;
  the abstract does not say it]**). Suggested added sentence: *"The free-fall time differs from the usual one by a
  term of order $v/c$, larger than any change of gauge the post-Newtonian literature allows itself, which may be why
  the metric isn't written this way there."* This also pre-empts a referee's question (is a 1PN expansion even
  well-ordered in this time?), which Area 5 should own. Severity: minor. Caveat on "wasn't found": see the
  unverified projectable-Hořava item in the table above.
- **Bullet 3 (`:33–38`), the catalogue of failing rules, "Nothing like it was found. It is the most distinctive
  part".** Plausible, and I found no such catalogue, but I did not search for one specifically. Two of the failing
  rules do have literature counterparts the bullet should name, because they are the rules a newcomer tries first:
  "flows added as vectors" with flat space is the metric of Cahill's and Kirkwood's proposals and (in Kerr–Schild
  rather than PG time) the superposed Kerr–Schild guess for binary data, known not to satisfy the constraints; and
  the one-body heuristic's failure to generalise is stated, without tests, by Visser. Suggested addition: *"Two of
  these rules have been proposed elsewhere as physics (see below); the catalogue tests them."* Severity: minor.
- **Bullet 4 (`:39–40`), the simulation, "code, not a claim".** Fair.
- **"In short" (`:58–62`).** Consistent with the bullets. "Physics: Nothing" is right only if Areas 4–5 confirm the
  argued steps; no change from this area.

### F5. The Kerr "no flat slicing" entry overstates, mislabels its source, and is not the analogue of step 2.2
- **Where:** `prior-work.md:13`: "Kerr has no flat slicing at all, not even a conformally flat one ([review])" and
  "The no-flat-slicing result is the literature's form of what step 2.2 found: with more than one body, space can't
  stay flat."
- **What is wrong:**
  1. The link (arXiv:2210.11057) is M. Visser and S. Liberati, "Painlevé–Gullstrand coordinates versus Kerr
     spacetime geometry", *Gen. Rel. Grav.* (2022) **[V, abstract]**: a research paper, not a review. Its abstract
     says the best achievable for Kerr is "unit lapse" with a "factorized unimodular 3-metric"; it does not itself
     state the no-go in the abstract.
  2. The no-go results are conditional: A. Garat and R. H. Price, "Nonexistence of conformally flat slices of the
     Kerr spacetime", *Phys. Rev. D* 61, 124011 (2000), arXiv:gr-qc/0002013 **[S]** (axisymmetric slices reducing
     to Schwarzschild-time slices, perturbative to second order in spin); J. A. Valiente Kroon, *Phys. Rev. Lett.*
     92, 041101 (2004), arXiv:gr-qc/0310048 **[S; journal ref from memory]** (maximal, non-boosted slices of
     stationary spacetimes with angular momentum); A. De Felice, F. Larrouturou, S. Mukohyama and M. Oliosi, "On the
     absence of conformally flat slicings of the Kerr spacetime", *Phys. Rev. D* 100, 124044 (2019), arXiv:1908.03456
     **[V, abstract]** (order by order in spin; fails at fifth order; no spatially flat form beyond linear order).
     "No flat slicing at all" is stronger than any of these proves.
  3. The Kerr obstruction is caused by one body's *spin* (at second order in $a$). Step 2.2's result is about
     several *non-spinning* bodies with unit lapse and an irrotational flow. They are different facts; neither
     implies the other. (And at linear order in spin a flat unit-lapse form does exist: F1.)
- **Fix:** replace with: *"For Kerr, no flat or conformally flat slicing has been found, and several theorems rule
  them out under stated assumptions (Garat and Price 2000; Valiente Kroon 2004; De Felice et al. 2019; see Visser
  and Liberati 2022 for what can be done). Flat free-fall slicings also fail for some single bodies without spin
  (Lin and Soo 2009)."* For the right-hand cell: *"Known. Flat slices are special to the simplest holes; step 2.2
  finds the same for two bodies without spin, which is a separate result. Its nearest counterpart in the literature
  is that superposed single-hole (Kerr–Schild) data for binaries don't satisfy Einstein's constraints until they are
  solved (Matzner, Huq and Shoemaker 1999)."*
- **Severity:** major (an overclaim about the literature plus a misleading inference). **Confidence:** high on 1 and
  2; high on 3 as logic.

### F6. Rows missing from the table; "What isn't new" doesn't match the table
- **Where:** `prior-work.md:10–21` and `:44–47`.
- **Missing rows** (the page says it compares "each piece, numbered as in The Model, Step by Step"):
  - **Step 3.1, carried space** ("a steady motion is only a change of frame"): a boosted single-hole flow. Known:
    boosted Kerr–Schild holes (Matzner et al. **[V]**), Natário's remark on Killing flows **[S]**. Row: "Known."
  - **Step 4.2**: see F1.
  - **Part 5, "A wave is a flow of space"** (`docs/part5.md:16–29`: a plane wave in the plane as flat space with
    $\mathbf u = \tfrac12(\dot h_+X + \dot h_\times Y, \ldots)$). This is the linear gauge change from TT gauge that
    moves $h_{ij}$ into $g_{0i}$. I found no paper that writes it in the site's words; the nearest is Jaén,
    arXiv:1807.06344 **[V, extract]**, which puts a plane wave into a related rigid form near a geodesic (not the
    Euclidean PG form). Row: "A gauge change at first order; the 'flow' reading wasn't found. Nearest: Jaén (2018)."
    **Unverified:** I did not search the detector-frame literature (Rakhmanov; Maggiore §1.3) for this form.
  - **Hawking radiation in PG coordinates:** P. Kraus and F. Wilczek, "A simple stationary line element for the
    Schwarzschild geometry, and some applications", arXiv:gr-qc/9406042 **[M]**, and M. K. Parikh and F. Wilczek,
    "Hawking radiation as tunneling", *Phys. Rev. Lett.* 85, 5042 (2000), arXiv:hep-th/9907001 **[S]**, which uses
    Painlevé's coordinates because they are "stationary and nonsingular through the horizon". Belongs in the Part 6
    row next to Unruh and Visser: it is the best-known use of exactly this time coordinate for Hawking's result.
- **"What isn't new" is shorter than the table.** The table calls these known, the list omits them: Hadamard
  regularisation of point masses (row at `:18`); the Burke–Thorne potential (`:19`); the breakdown of free-fall
  slicing at caustics (`:20`); the 3+1 equations and the standard 1PN metric (`:17`, covered loosely by "Each
  equation taken alone"). Add three bullets, plus the one from F2 and "A slowly spinning body as a swirl in a flat
  flow" from F1.
- **The seams row (`:20`)** cites only "[e.g.](https://arxiv.org/abs/gr-qc/0211028)". That is T. W. Baumgarte and
  S. L. Shapiro, "Numerical relativity and compact binaries", *Phys. Rep.* 376, 41 (2003) **[S: title and authors
  confirmed; I did not open it to confirm the geodesic-slicing passage]**. Name it in the text, and add the classic
  sources: L. Smarr and J. W. York, "Kinematical conditions in the construction of spacetime", *Phys. Rev. D* 17,
  2529 (1978) **[M]**, and Landau and Lifshitz, *The Classical Theory of Fields* §97 ("the synchronous reference
  system": caustics are unavoidable) **[M]**. Note also a distinction the row blurs: the literature's failure is of
  coordinates *comoving* with the fallers (shift zero); the site keeps Eulerian coordinates with a flow, so its
  seams are shocks of the eikonal solution (where families of free-fall paths meet), present even for bodies at rest
  by the Poincaré–Hopf argument, not only "folds an eccentric binary's flow has". The row's last sentence ("a
  property of the slicing, not of the flow picture") is right in spirit, but should say seams and folds both.
- **Severity:** minor each; together major for completeness.

### F7. Fringe and alternative "flowing space" proposals: only Cahill is named
- **Where:** `prior-work.md:49–54`.
- **What is there is fair**, checked: R. T. Cahill, "Dynamical 3-Space: A Review", arXiv:0705.4146 **[V, abstract]**
  is an alternative to GR, outside the mainstream, claiming effects GR lacks (a second constant $\alpha$ identified
  with the fine-structure constant; borehole anomalies) **[S]**.
- **Sharper distinction available.** As I recall Cahill's field equation **[M: check against his paper before
  using]**, it is $\partial_t(\nabla\cdot\mathbf v) + \nabla\cdot((\mathbf v\cdot\nabla)\mathbf v) +
  \tfrac{\alpha}{8}((\mathrm{tr}D)^2 - \mathrm{tr}D^2) = -4\pi G\rho$ with the flat flowing metric. With $\alpha = 0$
  that is the site's flat flow of steps 2.1/3.2 (the divergence of Bernoulli's equation), which from-outside.md shows
  is the "ball law" only for observers moving with the flow, and which the site's own tests fail at the first order
  beyond Newton for more than one body. And Cahill's extra term has the form of the Hamiltonian-constraint
  expression $K^2 - K_{ij}K^{ij}$ that the site shows must *vanish* (with curved space), not act as a source. If
  confirmed, the page can say: *"Cahill's equation without his extra term is this site's flat flow, which Part 2
  shows fails lunar ranging and light past Jupiter; general relativity mends it by curving space, his theory by
  adding a term."* That is a far better answer to "how is this different?" than "not accepted in mainstream
  physics".
- **Others a reader will meet, to add in a short list** (each one line, "how this differs"):
  - R. L. Kirkwood, "The physical basis of gravitation", *Phys. Rev.* 92, 1557 (1953); "Gravitational field
    equations", *Phys. Rev.* 95, 1051 (1954) **[M; the second DOI appeared in a search, titles not confirmed]**: an
    ether flowing at the free-fall velocity, light and matter moving through it by special relativity; reproduces
    the one-body results. The earliest "river" as physics. Differs: an ether theory with its own field equations.
  - W. Laschkarew (1926) **[S: Hamilton and Lisle cite it; its abstract "refers to aether currents"]**: historical.
  - T. Martin, "Testing the boundary conditions of general relativity near the Earth–Sun saddle point",
    arXiv:gr-qc/9806033 **[V, abstract]**; "On the motion of free material test particles in arbitrary spatial
    flows", arXiv:gr-qc/9807006 **[S]**; "General relativity and spatial flows: I. Absolute relativistic dynamics",
    arXiv:gr-qc/0006029 **[S]**: spatial flows of a physical substratum, with predicted new effects for satellites
    and a clock test at the Earth–Sun saddle point (a two-body flow question, the same place the site's seams sit).
    Differs: claims observable departures; the site's flow is a choice of time with no observable of its own.
    **Unverified:** how he combines two bodies' flows; I read abstracts only.
  - Einstein-æther theory: T. Jacobson and D. Mattingly, "Gravity with a dynamical preferred frame", *Phys. Rev. D*
    64, 024028 (2001), arXiv:gr-qc/0007031 **[M]**; and Hořava/khronometric gravity, whose projectable version
    *imposes* a lapse depending on time only **[S]**. Differs: there the unit timelike field (or preferred slicing)
    is a dynamical, physical field with coupling constants, constrained by binary pulsars; here the free-fall
    observers are test observers in ordinary GR and their slicing is one choice among many. Worth one sentence,
    because "space flows, clocks keep the flow's time" will be read by relativists as a preferred-frame claim.
  - Superfluid/analogue programmes (Volovik, *The Universe in a Helium Droplet* **[M]**; Barceló–Liberati–Visser
    **[M]**): the PG metric as an effective metric of a real fluid. Differs: analogue models reproduce kinematics
    (the metric), not Einstein's equations; the site's flow obeys the constraints.
  - N. Afshordi's "gravitational aether" (arXiv:0807.2639 **[M]**) is a different idea (a modified source for
    gravity), sharing only the name. Optional.
- **Also recommended:** retitle the section "Other flowing-space proposals" and open with the criterion that
  separates them: *does the proposal predict anything general relativity doesn't?* This site: no.
- **Severity:** minor (major for the "new picture, not a new theory" brief, since this is the section that draws the
  line). **Confidence:** high on Cahill and Martin's abstracts; Kirkwood and the form of Cahill's equation are from
  memory.

### F8. Smaller points on existing rows
- `:12` (one body): add who first *read* PG as flow or rain: Hamilton and Lisle themselves say the metric "has been
  discovered and rediscovered repeatedly" **[V]** and credit the rain frame to Taylor and Wheeler, *Exploring Black
  Holes* (2000), after Thorne, Price and MacDonald (1986); Lemaître (1933). Braeck and Grøn, arXiv:1204.0419
  **[V, abstract]**: confirmed as cited; note it covers Schwarzschild and de Sitter only. Minor.
- `:14`: "Only for stationary spacetimes whose geodesics separate": confirmed **[V]**. Add the journal reference
  (Gen. Rel. Grav. 44, 603 (2012)); none of the table's entries has one, while References does. Minor.
- `:15`: "the same slicing": accurate as a family (unit lapse, irrotational, geodesic), but Matarrese–Terranova's
  slices are orthogonal to the *matter's* worldlines, while the site's observers are test bodies falling from rest
  far away through vacuum. Say "the same kind of slicing". Minor.
- `:16`: correct (see table above). The PG statement is in arXiv:0905.2424; I did not find it in 0902.2416 (not
  opened). They add that these coordinates "have not been used so far in relativistic celestial mechanics", which
  the row could quote. Minor.
- `:17`: "Blanchet and Damour" is vague; the standard N-body 1PN references are Damour, Soffel and Xu (1991) or
  Blanchet–Damour–Iyer for the multipolar formalism **[M]**. Area 7's call.
- `:19`: "wasn't searched for separately": honest; I didn't search either. Still open.
- `:21`: fine; add Parikh–Wilczek (F6) and the Barceló–Liberati–Visser review.
- None of the works in F1–F3, F5–F7 is in `docs/appendix-c/references.md`, and several prior-work entries
  (Bini et al., Matarrese–Terranova, Xie–Kopeikin, Natário, Braeck–Grøn, Visser–Liberati, Baumgarte–Shapiro, Cahill)
  are linked only from the prior-work page. Either add a "Prior work" section to References or say that Prior Work
  carries its own citations. Minor.

---

## Suggested citations, by place

| Cite | Where | Priority |
| --- | --- | --- |
| Baines, Berry, Simpson & Visser, arXiv:2006.14258 | Spinning Bodies (at the swirl); new prior-work row for 4.2; References | High |
| Visser, gr-qc/0309072 | Part 1 hypothesis note; prior-work row 1; from-outside | High |
| Jaén & Molina, arXiv:1210.1137 and 1505.01291 | prior-work rows 1 and 3; "What looks new" bullet 1 | High |
| Natário, gr-qc/0110086 (and Santiago–Schuster–Visser, 2105.03079) | new prior-work row; from-outside "What flat space gets right" | High |
| Garat & Price; Valiente Kroon; De Felice et al. | prior-work row 2, replacing "(review)" | High |
| Matzner, Huq & Shoemaker, gr-qc/9805023 | prior-work row 2 / bullet 3; Part 2 where flows are added as vectors | Medium |
| Martel & Poisson, gr-qc/0001069 | prior-work row 1; One Potential at "$J = 0$" | Medium |
| Parikh & Wilczek; Kraus & Wilczek | Part 6; prior-work row for Part 6 | Medium |
| Smarr & York 1978; Landau–Lifshitz §97; name Baumgarte–Shapiro | prior-work seams row; Seams page | Medium |
| Kirkwood 1953–54; Martin 1998–2000; Jacobson & Mattingly; Barceló–Liberati–Visser | "Other flowing-space proposals" | Medium |
| Lin & Soo; Faraoni & Vachon; Czerniawski; Lentz; Fell & Heisenberg; Liberati et al. 2019 | prior-work table, in passing | Low |
| Nurowski, Schücking & Trautman 1999 | read first; likely prior-work row 1 or 3 | Unverified |

## Could not verify

- The projectable-case section of arXiv:1310.6666 (Hořava–Lifshitz PN with lapse a function of time only): unread;
  the likeliest hiding place for an equivalent of step 3.3.
- Nurowski–Schücking–Trautman (1999): not opened; known only through Visser's citation.
- Kirkwood's two papers, Laschkarew (1926), Kraus–Wilczek, Smarr–York, Landau–Lifshitz §97, Jacobson–Mattingly,
  Barceló–Liberati–Visser, Afshordi, Volovik, and the journal details of Baines et al. and Valiente Kroon: from
  memory.
- The explicit form of Cahill's field equation (F7): from memory.
- Lentz's and Fell–Heisenberg's metric assumptions (unit lapse, flat slices, gradient shift): abstracts don't state
  them; from memory plus a 2025 paper's description of the "Lentz/Fell–Heisenberg zero-vorticity" class **[S]**.
- That F1's metric matches step 4.2 in every sign and factor: judged from the abstract and the swirl's angular
  velocity $2GJ/c^2r^3$, not a term-by-term comparison.
- Whether Baumgarte–Shapiro's review contains the geodesic-slicing-caustic statement at the cited link.
- No dedicated search was made for prior use of the Burke–Thorne potential through Bernoulli's equation, for the
  wave-as-flow gauge in the detector literature, or for an earlier catalogue of failing flow rules.
