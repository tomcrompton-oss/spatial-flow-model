# Area 7: References

Reviewer: independent subagent, 2026-11-27. Scope: `docs/appendix-c/references.md` and every citation in the in-scope
pages (including the arXiv links in `docs/appendix-c/prior-work.md`, for existence only; their fairness is Area 8's).

## Top findings (most severe first)

1. **Major. The Jupiter experiment is misdescribed.** `docs/part3/one-potential.md:40` says Jupiter "passed within a
   few of its own radii" of the quasar. Fomalont and Kopeikin give 3.7 arcminutes, which is about 14 Jupiter radii.
2. **Major. The Nordtvedt limit quoted is not in the cited source.** Four pages say lunar laser ranging gives
   $\eta$ "under 10⁻⁴". The only reference given (Williams, Turyshev and Boggs 2004) has
   $\eta = (4.4 \pm 4.5) \times 10^{-4}$. A limit near 10⁻⁴ needs a later paper, which the site doesn't cite.
3. **Major. Most measurement claims carry no citation on the page.** Cassini, the Jupiter experiment, de Sitter's
   19.2 mas a year, the Nordtvedt limit, the Hulse–Taylor "0.9983 ± 0.0016" and "3.5 metres a year", the double
   pulsar, Steinhauer 2019, LAGEOS, Gravity Probe B and GPS are stated with no author, year or link. Only
   `part2/curved-space.md:11` names its source. Several have an entry in `references.md` that the page never points
   to; five have no entry at all (Steinhauer, LAGEOS, Gravity Probe B, GPS, Lense–Thirring).
4. **Major (for Areas 4 and 5). The Hulse–Taylor "0.999991 of GR's" is not measured against the published GR value.**
   `docs/part5.md:146` gives $-2.40343 \times 10^{-12}$. Weisberg and Huang's GR prediction is
   $-2.40263 \times 10^{-12}$, so the ratio to the published value is 1.00033. The 0.999991 is against the
   Peters–Mathews formula at the model orbit's own period, 27911.22 s, which is 4.2 s longer than the pulsar's.
5. **Minor to major. The reference for the post-Newtonian metric is not the one the code uses.**
   `references.md:96–99` says `PostNewtonian` in `engine/metric.py` is the metric of Will's *Theory and Experiment*.
   The code's own docstring cites Poisson and Will, *Gravity* (2014), ch. 7–9, harmonic coordinates. That book is not
   in the reference list.
6. **Minor. Every reference in `references.md` exists as cited.** All the papers and books listed check out on authors,
   title, journal, volume, pages and year. The only bibliographic slips are a missing "Second paper" in de Sitter's
   title and an arXiv link (Blanchet) that now opens a retitled 2024 revision.
7. **Minor. Citation style is inconsistent** across pages (five different in-text forms), and nine entries lack a DOI
   that exists.

**What I did not get to, or could not verify:**

- The exact current lunar-laser-ranging value of $\eta$ from Hofmann and Müller (2018) and Biskupek, Müller and Torre
  (2021). Both papers exist (Crossref), but I could not read the numbers from a clean source. Unverified.
- Cassini's closest approach (I recall 1.6 solar radii) could not be confirmed online. Unverified.
- Books (Chandrasekhar, Maggiore, Will 2018, Poisson and Will): existence and edition confirmed; I did not check that
  specific formulae are in them.
- Kopeikin and Xie's "Gullstrand–Painlevé" gauge case (`prior-work.md:16`): the two papers exist, but neither
  abstract mentions it and I did not read the full texts. Unverified; Area 8 should check.
- Hamilton and Lisle's equation 77 was confirmed from the ar5iv text. Other equation-level uses were not checked.
- The three orientation pages were read only where they cite something.

**How things were checked.** DOIs were looked up in Crossref (curl; script and DOI list in
`notes/review/scratch/area7/`). arXiv numbers were opened on arxiv.org. Numbers from Williams et al., Fomalont and
Kopeikin, Weisberg and Huang, and Hamilton and Lisle were read from the arXiv abstract or ar5iv full text. The
Hulse–Taylor figure was checked by reading `studies/binary_inspiral.py` and the existing log
`logs/binaryInspiral/binaryInspiral_2026-11-24_20-35-16/checks.log`; no study was rerun. Nothing in `docs/` was edited.

---

## Table 1: the references in `docs/appendix-c/references.md`

"Yes" in the second column means authors, title, journal, volume, pages and year all match Crossref or arXiv.

| Reference (line) | Exists as cited? | Supports the use? | Where cited on the site |
| --- | --- | --- | --- |
| Hamilton and Lisle 2008, AJP 76, 519–532 (8) | Yes | Yes. Eq. 77 is the equation of motion `engine/kerr.py` names. The paper's introduction supports "it had been thought that no river model exists" and "special property of stationary black holes". | `part1/hypothesis.md:51`, `part1/rotating-black-holes.md:4–6`, `part4/spinning-bodies.md:4,61`, `prior-work.md:12–13` |
| Gullstrand–Painlevé coordinates (16) | Wikipedia link only; no primary source | Yes, but see finding 7.3 | `part1/hypothesis.md:50`, `part1/conclusion.md:33`, `part1/rotating-black-holes.md:17`, `prior-work.md:12` |
| Hamilton, *Inside Black Holes* (22) | Yes (link resolves) | Background only | Nowhere |
| Doran 2000, PRD 61, 067503 (27) | Yes. Journal title drops the "A"; no DOI given (10.1103/PhysRevD.61.067503) | Yes | `part1/rotating-black-holes.md:30`, `prior-work.md:13` |
| Boyer and Lindquist 1967, JMP 8, 265–281 (33) | Yes | Yes | Nowhere on a page (code only) |
| Chandrasekhar 1983/1998 (39) | Yes | Not checked at formula level | Nowhere on a page (code only) |
| Bardeen, Press and Teukolsky 1972, ApJ 178, 347–369 (44) | Yes | Yes (the ISCO and photon-orbit formulae are this paper's) | Nowhere on a page; `appendix-a/viewers.md:28` uses the results unnamed |
| The Kerr metric (50) | Wikipedia only | Background | Nowhere |
| Schwarzschild geodesics (55) | Wikipedia only | Yes, as a pointer | `part1/tests/bending.md:23`, `precession.md:34` (generic "see References") |
| Shapiro 1964, PRL 13, 789–791 (61) | Yes | Yes for the proposal and formula. Not for "the delay was first seen" (`shapiro.md:11`), which is Shapiro et al. 1968. | `part1/tests/shapiro.md:35` (generic link) |
| Hamilton–Jacobi, Euler's two centres, Poincaré–Hopf, Jacobi's constant (68–86) | Wikipedia only | Yes, as pointers | `part2/multiple-bodies.md:21–27` links the same Wikipedia pages directly |
| Arnowitt, Deser and Misner 1962 (88) | Yes (ch. 7, pp. 227–265; arXiv:gr-qc/0405109) | Yes | `prior-work.md:17` by name only |
| Will 2018, *Theory and Experiment*, 2nd ed. (96) | Yes | Partly: see finding 5 | `part2/deriving-curved-space.md:90` |
| Will 2014, LRR 17, 4 (101) | Yes | Yes, but it gives $\eta = (4.4 \pm 4.5) \times 10^{-4}$, not under 10⁻⁴ | Nowhere on a page |
| Einstein, Infeld and Hoffmann 1938, Ann. Math. 39, 65–100 (106) | Yes | Yes | `part5.md:140` by name; `prior-work.md:17` |
| Blanchet 2014, LRR 17, 2 (112) | Yes. The arXiv link now opens the 2024 revision, retitled "Post-Newtonian theory for gravitational waves", LRR 27, 4 | Yes | `part4/moving-with-its-own-space.md:21` |
| Pound and Rebka 1960, PRL 4, 337–341 (121) | Yes | Yes (22.5 m) | **Nowhere.** The entry points to `redshift.md`, which never mentions the experiment |
| Bertotti, Iess and Tortora 2003, Nature 425, 374–376 (125) | Yes | Yes: $\gamma - 1 = (2.1 \pm 2.3) \times 10^{-5}$. See finding 3.2 on wording | `part3/curving-the-turning-flow.md:8` ("Cassini", no citation) |
| Williams, Turyshev and Boggs 2004, PRL 93, 261101 (129) | Yes. No DOI given (10.1103/PhysRevLett.93.261101) | (2.8 ± 4.1) mm: yes. De Sitter to under 1%: yes ($K_{gp} = -0.0019 \pm 0.0064$). Nordtvedt under 10⁻⁴: **no** | `part2/curved-space.md:11` (the only named in-text citation of a measurement) |
| Fomalont and Kopeikin 2003, ApJ 598, 704–711 (135) | Yes. No DOI given (10.1086/378785) | Date, 50 µas and 10 µas: yes. "A few radii": **no** | `part3/one-potential.md:40` (no citation) |
| de Sitter 1916, MNRAS 77, 155–184 (140) | Yes, but the title should end "Second paper" | Yes | `part3/one-potential.md:10` by name only |
| Nordtvedt 1968, Phys. Rev. 169, 1017–1025 (144) | Yes | Yes for the effect. The lunar test itself is Nordtvedt, Phys. Rev. 170, 1186 (1968) | `part4/each-body-in-the-others-flow.md:74` by name only |
| Hulse and Taylor 1975, ApJ 195, L51–L53 (149) | Yes | Yes | `part5.md:146` by name |
| Weisberg and Huang 2016, ApJ 829, 55 (151) | Yes. No DOI given (10.3847/0004-637X/829/1/55) | Yes: 0.9983 ± 0.0016; masses 1.438 and 1.390 | `part5.md:146` (number quoted, source not named) |
| Kramer et al. 2021, PRX 11, 041050 (155) | Yes. No DOI given (10.1103/PhysRevX.11.041050) | Yes | `part4/each-body-in-the-others-flow.md:29` ("the double pulsar", no citation) |
| Maggiore 2007 (162) | Yes | Not checked at formula level | Nowhere on a page |
| Peters and Mathews 1963; Peters 1964 (168) | Yes, both | Yes | `part5.md:129,147–148` by name |
| Burke 1971, JMP 12, 401–418 (174) | Yes | Yes, but "Burke–Thorne" also needs Thorne 1969 | `part5.md:111` by name; `prior-work.md:19` |
| Hawking 1975, CMP 43, 199–220 (180) | Yes | Yes, but the page says "In 1974", which is the Nature letter | `part6/index.md:3` by name |
| Unruh 1976, PRD 14, 870–892; Unruh 1981, PRL 46, 1351–1353 (184) | Yes, both | Yes | `part6/index.md:17,92` by name and year |
| Visser 1998, CQG 15, 1767–1791 (191) | Yes. No DOI given (10.1088/0264-9381/15/6/024) | Yes | `prior-work.md:21` |
| Baez and Bunn 2005, AJP 73, 644–652 (198) | Yes. No DOI given (10.1119/1.1852541) | Yes | `conclusion/from-outside.md:13` |
| Jacobson 1995, PRL 75, 1260–1263 (203) | Yes. No DOI given (10.1103/PhysRevLett.75.1260) | Yes | `conclusion/from-outside.md:94` |
| Carlson 1995, Numer. Algorithms 10, 13–26 (210) | Yes | Yes | Nowhere on a page (code only) |
| NIST DLMF ch. 19 and 22 (216) | Yes | Yes | Nowhere on a page |
| Material for MkDocs; GitHub Pages (223–227) | Yes | n/a | n/a |

## Table 2: papers cited on pages but missing from `references.md`

All are in `docs/appendix-c/prior-work.md`, as bare arXiv links. Each arXiv number opens the paper named.

| Paper (line in prior-work.md) | Exists as cited? | Journal reference to add |
| --- | --- | --- |
| Braeck and Grøn, "A river model of space", arXiv:1204.0419 (12) | Yes | *Eur. Phys. J. Plus* 128, 24 (2013) |
| Natário, "Painlevé–Gullstrand coordinates for the Kerr solution", arXiv:0805.0206 (13) | Yes | *Gen. Relativ. Gravit.* 41, 2579–2586 (2009) |
| "review", arXiv:2210.11057 (13) | Yes: Visser and Liberati, "Painlevé–Gullstrand coordinates versus Kerr spacetime geometry" | *Gen. Relativ. Gravit.* (2022), doi:10.1007/s10714-022-03025-z. The link text should name the authors. |
| Bini, Geralico and Jantzen, arXiv:1408.5259 (14) | Yes | *Gen. Relativ. Gravit.* 44, 603 (2012) |
| Matarrese and Terranova, arXiv:astro-ph/9511093 (15) | Yes | *MNRAS* 283, 400–418 (1996) |
| Xie and Kopeikin, arXiv:0905.2424 (16) | Yes | Proc. IAU Symposium 261 (submitted, per arXiv). "Gullstrand–Painlevé" case unverified. |
| Kopeikin and Xie, arXiv:0902.2416 (16) | Yes. The full title continues "... and a New Generation of Lunar Laser Ranging" | *Acta Phys. Slov.* 60, 393–495 (2010) |
| "e.g.", arXiv:gr-qc/0211028 (20) | Yes: Baumgarte and Shapiro, "Numerical relativity and compact binaries" | *Phys. Rep.* 376, 41–131 (2003). The link text should name it. |
| Cahill "review", arXiv:0705.4146 (51) | Yes: "Dynamical 3-Space: A Review" | In *Ether Space-time and Cosmology*, eds. Duffy and Levy (Apeiron, 2009), 135–200 |
| "Blanchet and Damour", "Blanchet and Faye", "Hadamard" (17–18) | Named with no citation at all | Could not check: no paper is identified |

---

## Findings

### 1. The Jupiter experiment: "within a few of its own radii"

- **Where:** `docs/part3/one-potential.md:40–42`.
- **What is wrong:** "Jupiter passed within a few of its own radii of a distant quasar."
- **Why it matters:** Fomalont and Kopeikin's abstract gives the closest approach as 3.7 arcminutes. Jupiter's
  angular radius that day was about 16 arcseconds (my calculation, from its distance of about 6.1 AU), so the quasar
  was about 14 Jupiter radii away. The paper's own figure agrees: a static deflection of 1190 µas is 1/14 of the
  16.3 mas at Jupiter's limb. The page then tests the model at 1 and 10 Jupiter radii and reads "twice the radio
  telescopes' precision at 10 Jupiter radii" as a failure, so the geometry of the real measurement matters.
- **The fix:** "On 8 September 2002, Jupiter passed 3.7 arcminutes, about 14 of its own radii, from the quasar
  J0842+1835. The Very Long Baseline Array and the Effelsberg telescope measured how far Jupiter bent the quasar's
  signal: about 1,190 microarcseconds, including a part of about 50 that comes from Jupiter's motion, with positions
  good to under 10 (Fomalont and Kopeikin, 2003)."
- **Also:** what the 50 µas term means was disputed (Fomalont and Kopeikin read it as the speed of gravity; Will and
  others as the speed of light). The site's wording, "the part that comes from Jupiter's motion", is neutral and
  safe. Keep it that way.
- **Severity:** major. **Confidence:** high on 3.7 arcminutes; the 16 arcsecond radius is my own arithmetic.

### 2. Nordtvedt's $\eta$: "under about 10⁻⁴"

- **Where:** `docs/part4/each-body-in-the-others-flow.md:74`; `docs/part4/moving-with-its-own-space.md:111`;
  `docs/part4/conclusion.md:34`; `docs/part4/bodies-moved-by-the-flow.md:37` ("to 1 part in 10⁴").
- **What is wrong:** "under about 10⁻⁴ from lunar laser ranging". The site's only lunar-ranging reference gives
  $\eta = (4.4 \pm 4.5) \times 10^{-4}$ (verified in the abstract), which bounds $|\eta|$ at about 9 × 10⁻⁴. Will
  (2014) quotes the same value.
- **Why it matters:** the number on the page is five to nine times tighter than its source. It doesn't change any
  verdict (the failing models have $\eta$ of −0.76 and −1.56), but it is a measurement misquoted.
- **The fix, either of:**
  - keep the 2004 source and write "under about 10⁻³ ($\eta = (4.4 \pm 4.5) \times 10^{-4}$; Williams, Turyshev and
    Boggs, 2004)";
  - or cite a later analysis and keep "about 10⁻⁴": F. Hofmann and J. Müller, "Relativistic tests with lunar laser
    ranging", *Classical and Quantum Gravity* 35, 035015 (2018), doi:10.1088/1361-6382/aa8f7a. I recall its value as
    $\eta = (-0.2 \pm 1.1) \times 10^{-4}$ but could not confirm the digits online: **unverified**, check before using.
- **Also:** `bodies-moved-by-the-flow.md:37` reads "the Earth and Moon falling towards the Sun, to 1 part in 10⁴".
  The two bodies' accelerations agree to about 1 part in 10¹³ ($(-1.0 \pm 1.4) \times 10^{-13}$ in the same paper).
  The 10⁻⁴ is $\eta$. Write "Nordtvedt's $\eta$ to a few parts in 10⁴".
- **Severity:** major (a quoted limit that its source doesn't give).

### 3. Measurement claims with no citation on the page

`references.md` lists most of these sources, but the pages don't point to them. A reader on the page can't tell where
a number comes from. For each, add "(Author, year)" linked to the reference list, as `curved-space.md:11` does.

| # | Where | Claim | Source to cite | In `references.md`? |
| --- | --- | --- | --- | --- |
| 3.1 | `part2/curved-space.md:91,104` | "positions ... to better than 10 microarcseconds" | Fomalont and Kopeikin 2003 (rms under 10 µas: verified) | Yes |
| 3.2 | `part3/curving-the-turning-flow.md:8–10`; `part3/dynamic-models.md:54`; `part3/conclusion.md:35` | Cassini "confirmed general relativity's bending to 2 parts in 10⁵ ... about 0.01 milliarcseconds" | Bertotti, Iess and Tortora 2003 | Yes |
| 3.3 | `part3/one-potential.md:12–13`; `part3/dynamic-models.md:29–30,56` | de Sitter's precession "19.2 milliarcseconds a year ... to better than 1%" | The 1% is Williams et al. 2004 (0.64%: verified). The 19.2 mas a year is not in that paper. Will (2014) gives "about 2 arcseconds per century"; cite it, or Bertotti, Ciufolini and Bender, PRL 58, 1062 (1987) (**unverified**, from memory). | Partly |
| 3.4 | `part3/one-potential.md:40–42` | The Jupiter experiment | Fomalont and Kopeikin 2003 | Yes |
| 3.5 | `part4/each-body-in-the-others-flow.md:29–30`; `bodies-moved-by-the-flow.md:35` | "In the double pulsar ... it agrees with general relativity" | Kramer et al. 2021 | Yes |
| 3.6 | `part4/each-body-in-the-others-flow.md:62–63`; `appendix-b/each-body-separately.md:33` | A self-accelerating centre "the pulsars rule out" | Will 2014, section on conservation-law tests (the limit on PPN $\zeta_2$ from PSR B1913+16). **Unverified** that the section says this in these terms. | The review is; the page doesn't cite it |
| 3.7 | `part5.md:146` | "observed: 0.9983 ± 0.0016 of GR" | Weisberg and Huang 2016 (verified) | Yes |
| 3.8 | `part4/moving-with-its-own-space.md:117`; `part4/conclusion.md:54–55` | "the Hulse–Taylor pulsar's orbit shrinks by 3.5 metres a year" | Widely quoted; I found it only in secondary sources. Weisberg and Taylor's reviews are the likely primary source. **Unverified** at primary level. | No |
| 3.9 | `part6/index.md:32` | "In 2019 Jeff Steinhauer's group reported thermal sound" | J. R. Muñoz de Nova, K. Golubkov, V. I. Kolobov and J. Steinhauer, "Observation of thermal Hawking radiation and its temperature in an analogue black hole", *Nature* 569, 688–691 (2019), doi:10.1038/s41586-019-1241-0 (verified) | **No** |
| 3.10 | `part4/spinning-bodies.md:74–75`; `conclusion/step-by-step.md:125` | LAGEOS and Gravity Probe B measured frame dragging | I. Ciufolini and E. C. Pavlis, "A confirmation of the general relativistic prediction of the Lense–Thirring effect", *Nature* 431, 958–960 (2004), doi:10.1038/nature03007; C. W. F. Everitt et al., "Gravity Probe B: final results of a space experiment to test general relativity", *Physical Review Letters* 106, 221101 (2011), doi:10.1103/PhysRevLett.106.221101 (both verified) | **No** |
| 3.11 | `part2/potential-flow.md:109` | "GPS would notice within seconds" | N. Ashby, "Relativity in the Global Positioning System", *Living Reviews in Relativity* 6, 1 (2003), doi:10.12942/lrr-2003-1 (verified). The "within seconds" is the site's own estimate; say so. | **No** |
| 3.12 | `part2/curved-space.md:8`; `part2/potential-flow.md:115` | Lunar laser ranging measures "to millimetres" | Williams et al. 2004 report about 2 cm rms. Millimetres is APOLLO: T. W. Murphy et al., "APOLLO: millimeter lunar laser ranging", *Classical and Quantum Gravity* 29, 184005 (2012), doi:10.1088/0264-9381/29/18/184005 (verified). Cite it, or write "to a centimetre or two, and now to millimetres". | **No** |
| 3.13 | `part1/tests/shapiro.md:11` | "The delay was first seen by bouncing radio waves off Mercury and Venus" | I. I. Shapiro, G. H. Pettengill, M. E. Ash, M. L. Stone, W. B. Smith, R. P. Ingalls and R. A. Brockelman, "Fourth test of general relativity: preliminary results", *Physical Review Letters* 20, 1265–1269 (1968), doi:10.1103/PhysRevLett.20.1265 (verified; authors after the fourth from memory) | **No** |
| 3.14 | `part1/tests/redshift.md` (whole page) | No measurement is cited, though `references.md:123` says Pound and Rebka is used here | Add a sentence, e.g. "Pound and Rebka first measured it, in 1960, over 22.5 m of a tower", or remove the page link from the entry | Yes, but orphaned |

- **Severity:** major as a group (the brief counts a missing citation for a key claim as major); each alone is minor.
- **On 3.2, wording:** Cassini measured the frequency shift of the radio link, which gives $\gamma$; it did not
  measure the bending. $\gamma$ is good to 2.3 parts in 10⁵, so the bending, which goes as $(1+\gamma)/2$, is good to
  about 1 part in 10⁵. The page's 0.01 mas at 2 solar radii is right (870 mas × 1.15 × 10⁻⁵) but is the site's
  conversion. Suggested: "It confirmed general relativity's $\gamma$ to 2 parts in 10⁵ (Bertotti, Iess and Tortora,
  2003). For light passing at 2 solar radii that is a bending good to about 0.01 milliarcseconds."

### 4. Hulse–Taylor: which "GR's" the 0.999991 is against (for Areas 4 and 5)

- **Where:** `docs/part5.md:146`; `docs/conclusion/step-by-step.md:112`; `studies/binary_inspiral.py:24`.
- **What is wrong:** "$-2.40343 \times 10^{-12}$, **0.999991 of GR's** (observed: 0.9983 ± 0.0016 of GR)". The two
  "GR"s differ. The observed ratio is against Weisberg and Huang's prediction, $-2.40263 \times 10^{-12}$ (confirmed
  from a 2023 review that quotes the paper; the study's docstring gives the same number). The 0.999991 is against the
  Peters–Mathews formula at the model orbit's own period and eccentricity, 27911.22 s and 0.6171704, which gives
  $-2.40345 \times 10^{-12}$ (from the existing log). The pulsar's period is 27906.98 s.
- **Why it matters:** against the published GR value the model's rate is 1.00033, not 0.999991. That is still well
  inside the measurement's ±0.0016, so the pass stands. But the row puts five-nines agreement beside a published
  measurement, and the agreement is with a formula at a slightly different orbit.
- **The fix:** say what the ratio is against: "0.999991 of the Peters–Mathews rate for the same orbit (the published
  prediction for the pulsar is $-2.40263 \times 10^{-12}$; observed: 0.9983 ± 0.0016 of it, Weisberg and Huang,
  2016)". Or start the model's orbit so that its own period is the pulsar's.
- **Severity:** major (overstated precision next to a measurement). **Checked by:** reading the study and its log,
  not by rerunning.

### 5. The post-Newtonian metric's source

- **Where:** `docs/appendix-c/references.md:96–99`; `docs/part2/deriving-curved-space.md:90`;
  `engine/metric.py:391`.
- **What is wrong:** the entry for Will (2018) says it has the metric "which `engine/metric.py`'s `PostNewtonian`
  is". The class's docstring cites "Poisson & Will, Gravity, ch. 7-9" and "harmonic coordinates", and its
  $g_{tt}$ carries the harmonic-gauge term $\tfrac12\,\partial_t^2\sum GMr$. Will's book works mainly in the standard
  post-Newtonian gauge, where that term is moved into $g_{tj}$. `conclusion/from-outside.md:101` also says "its usual
  (harmonic) coordinates".
- **Why it matters:** a reader checking the reference metric against the cited book will find a different form. For
  bodies at rest (`deriving-curved-space.md:90`) the two gauges agree, so that citation is fine.
- **The fix:** add to `references.md`: "**E. Poisson and C. M. Will, *Gravity: Newtonian, Post-Newtonian,
  Relativistic* (Cambridge University Press, 2014).** [doi:10.1017/CBO9781139507486](https://doi.org/10.1017/CBO9781139507486)
  General relativity's first post-Newtonian metric of moving point bodies in harmonic coordinates (chapters 7–9),
  which `engine/metric.py`'s `PostNewtonian` is." Reword Will's entry to "the framework for its tests, and the same
  metric in the standard post-Newtonian gauge".
- **Severity:** minor to major. **Confidence:** medium. I verified that the book exists and what the code cites; I
  did not open either book to compare the metric forms, which I state from memory.

### 6. Bibliographic corrections in `references.md`

Every entry exists. These are the slips, with corrected text.

- **6.1 de Sitter (line 140), minor.** The title lacks its part. There are three papers with this title; volume 77 is
  the second. Corrected: "**W. de Sitter, "On Einstein's theory of gravitation and its astronomical consequences.
  Second paper", *Monthly Notices of the Royal Astronomical Society* 77, 155–184 (1916).**"
- **6.2 Blanchet (lines 112–114), minor.** The citation is right for the 2014 article, but arXiv:1310.1528 now opens
  the 2024 revision under a new title. Either keep the DOI and add "(2014 version; the arXiv listing is now the 2024
  revision)", or cite the current one: "**L. Blanchet, "Post-Newtonian theory for gravitational waves", *Living
  Reviews in Relativity* 27, 4 (2024).** [arXiv:1310.1528](https://arxiv.org/abs/1310.1528)". The in-text citation at
  `part4/moving-with-its-own-space.md:21` uses the 2014 title.
- **6.3 Missing DOIs, minor.** Nine journal entries give only an arXiv link. All verified in Crossref:
  - Doran: doi:10.1103/PhysRevD.61.067503
  - Williams, Turyshev and Boggs: doi:10.1103/PhysRevLett.93.261101
  - Fomalont and Kopeikin: doi:10.1086/378785
  - Weisberg and Huang: doi:10.3847/0004-637X/829/1/55
  - Kramer et al.: doi:10.1103/PhysRevX.11.041050
  - Visser: doi:10.1088/0264-9381/15/6/024
  - Baez and Bunn: doi:10.1119/1.1852541
  - Jacobson: doi:10.1103/PhysRevLett.75.1260
  - Arnowitt, Deser and Misner: add "ch. 7, pp. 227–265" and the republication, *General Relativity and Gravitation*
    40, 1997–2027 (2008), doi:10.1007/s10714-008-0661-1
- **6.4 Hulse–Taylor entry (lines 149–153), minor.** Two references share one bold heading joined by "·", and the
  DOI of the first sits between them. Split into two entries. The Peters (168–171) and Unruh (184–187) pairs have the
  same form.
- **6.5 Hawking (line 180 against `part6/index.md:3`), minor.** The page says "In 1974"; the entry is the 1975 paper.
  Add: "**S. W. Hawking, "Black hole explosions?", *Nature* 248, 30–31 (1974).**
  [doi:10.1038/248030a0](https://doi.org/10.1038/248030a0)" (verified).
- **6.6 "Each entry says where on the site it is used" (line 3–4), minor.** Eleven entries name no page: *Inside
  Black Holes*; Boyer–Lindquist; Chandrasekhar; Bardeen, Press and Teukolsky; the Kerr metric; Euler's two centres;
  Will 2014; Carlson; DLMF; and the two tools. Some name a code file instead. Add the page, or change the sentence to
  "where on the site or in the code".
- **6.7 Pound–Rebka's page link (line 123), minor.** Points to a page that doesn't mention it (see 3.14).

### 7. Named effects and standard results without a primary reference

- **7.1 Burke–Thorne (`part5.md:111`; `references.md:174–176`), minor.** Only Burke is cited. Add: "**K. S. Thorne,
  "Nonradial pulsation of general-relativistic stellar models. IV. The weak-field limit", *The Astrophysical Journal*
  158, 997 (1969).** [doi:10.1086/150259](https://doi.org/10.1086/150259)" (verified in Crossref; end page not
  given there). The formula on the page, $\Phi_{RR} = \frac{G}{5c^5}x_ix_jQ^{(5)}_{ij}$, is the standard one if $Q$
  is the trace-free quadrupole. The page says "quadrupole moment"; `engine/radiation.py:11` says "tracefree". Say
  "trace-free" on the page.
- **7.2 Lense–Thirring (`part4/spinning-bodies.md:49`), minor.** "The textbook formula, Lense and Thirring's" has no
  reference. Add: J. Lense and H. Thirring, "Über den Einfluss der Eigenrotation der Zentralkörper auf die Bewegung
  der Planeten und Monde nach der Einsteinschen Gravitationstheorie", *Physikalische Zeitschrift* 19, 156–163 (1918).
  **Unverified online** (from memory; the search returned nothing on it).
- **7.3 Gullstrand and Painlevé (`references.md:16`), minor.** A Wikipedia link stands in for the two papers the
  whole of Part 1 rests on. Add: "**P. Painlevé, "La mécanique classique et la théorie de la relativité", *Comptes
  Rendus de l'Académie des Sciences* 173, 677–680 (1921)** · **A. Gullstrand, "Allgemeine Lösung des statischen
  Einkörperproblems in der Einsteinschen Gravitationstheorie", *Arkiv för Matematik, Astronomi och Fysik* 16(8), 1–15
  (1922).**" Confirmed from a secondary citation, not the originals.
- **7.4 The periastron formula (`part4/each-body-in-the-others-flow.md:28`), minor.**
  "$6\pi\,(GMn)^{2/3}/(c^2(1-e^2))$ ... the same for any two masses with the same total" has no source. It is
  Robertson's result from the EIH equations: H. P. Robertson, "Note on the preceding paper: the two body problem in
  general relativity", *Annals of Mathematics* 39, 101–104 (1938), doi:10.2307/1968715 (verified; end page from
  memory).
- **7.5 "GR's own rate is Peters' × $(1 - 2.9x)$" (`part5.md:179`), minor.** No source, and it holds only for equal
  masses: the coefficient is $743/336 + 11\eta/4$, which is 2.90 at $\eta = 1/4$ and 2.21 for a test mass. Cite
  Blanchet (already in the list) and add "for equal masses". **Confidence:** medium; the coefficient is from memory
  of the standard first post-Newtonian chirp rate, not checked online.
- **7.6 Nordtvedt (`references.md:144`), minor.** The cited paper is the theory. The proposal to test it with the
  Moon is K. Nordtvedt, "Testing relativity with laser ranging to the Moon", *Physical Review* 170, 1186–1187 (1968),
  doi:10.1103/PhysRev.170.1186 (verified). Add it beside the first.
- **7.7 Hadamard regularization (`part4/moving-with-its-own-space.md:19–21`; `prior-work.md:18`), minor.** The page
  cites Blanchet's review, which is adequate. `prior-work.md:18` names "Blanchet and Faye's post-Newtonian point
  masses" and line 17 "Blanchet and Damour" with no paper. Either cite them (for Blanchet and Faye, "Hadamard
  regularization", *Journal of Mathematical Physics* 41, 7675 (2000): **unverified**, from memory) or point to the
  review's sections.
- **7.8 Kerr has no conformally flat slicing (`prior-work.md:13`; `part1/rotating-black-holes.md:27–29`), minor.**
  The link is to Visser and Liberati's paper, labelled only "review". The original result is Garat and Price, *Physical
  Review D* 61, 124011 (2000) (**unverified**, from memory). Hamilton and Lisle's introduction makes the same
  statement, which supports the page's "It had been thought".
- **7.9 The Kerr metric (`references.md:50`), minor.** Wikipedia only. The primary is R. P. Kerr, "Gravitational
  field of a spinning mass as an example of algebraically special metrics", *Physical Review Letters* 11, 237–238
  (1963), doi:10.1103/PhysRevLett.11.237 (verified).
- **7.10 Hawking power table (`part6/index.md:132–136`), minor.** "Power (light only, approximate)" has no source or
  formula. If it is the black-body estimate, say so; the standard reference for real emission rates is D. N. Page,
  *Physical Review D* 13, 198–206 (1976), doi:10.1103/PhysRevD.13.198 (verified to exist; I did not compare the
  numbers).
- **7.11 Already adequate.** Shapiro, de Sitter, Einstein–Infeld–Hoffmann, Peters, Doran, Hamilton–Lisle, Unruh,
  Visser, Baez–Bunn and Jacobson are named and listed. The Principia propositions at `part2/hollow-sphere.md:14`
  (Book I, Propositions 70 and 71) are the shell theorems as I recall them; not checked online.

### 8. Citation style

- **What is wrong:** five in-text forms are in use.
  - Author and year, no link: `part2/curved-space.md:11` "(Williams, Turyshev and Boggs, 2004)".
  - Full citation inline, first page only: `conclusion/from-outside.md:13,94` ("*American Journal of Physics* 73, 644,
    2005"), where `references.md` has "73, 644–652 (2005)".
  - Title in italics with the journal in roman: `part1/rotating-black-holes.md:5`. `references.md` puts titles in
    quotation marks and journals in italics.
  - Title and journal with no year or volume: `part4/moving-with-its-own-space.md:21` (Blanchet);
    `part2/deriving-curved-space.md:90` (Will, no edition or year).
  - A bare "see References" link that names no entry: `part1/tests/bending.md:23`, `precession.md:34`,
    `shapiro.md:35`.
  - `prior-work.md` uses arXiv links alone, twice with link text that hides the paper ("review", "e.g.").
- **Why it matters:** a reader can't predict how to find a source, and Parts 3 to 6 mostly name an experiment with no
  route to the reference at all.
- **The fix:** one form everywhere: "(Author, year)" linked to an anchor on the entry in `references.md`, e.g.
  `[Williams, Turyshev and Boggs, 2004](../appendix-c/references.md#measurements)`. Keep full details only in
  `references.md`. Add the `prior-work.md` papers (Table 2) to `references.md` under a "Prior work" heading.
- **Inside `references.md`:** the form is consistent (bold citation, quoted title, italic journal, volume, pages,
  year in brackets), apart from 6.3 and 6.4, and seven "Overview" entries that are Wikipedia links. Those are fine as
  pointers for the intended reader, but each should sit beside a primary or textbook source where one is cited for a
  result (7.3, 7.9).
- **Severity:** minor.

### 9. Small points

- `docs/part3/one-potential.md:13` "for fifty years": the cited 2004 analysis used data from 1970 to April 2004. True
  of ranging today; fine if the citation is to a current analysis, slightly off if to 2004. Minor.
- `docs/part3/conclusion.md:37` and `part4/conclusion.md:36` "measured: under 0.01": matches
  $K_{gp} = -0.0019 \pm 0.0064$. Supported; add the citation.
- `docs/part5.md:140` cites Einstein–Infeld–Hoffmann by name with a link to a site page, not to the reference.
- `references.md:104` (Will 2014) says it covers "the measurements the site's tests quote". The Jupiter experiment and
  Weisberg and Huang (2016) are not in it or postdate it; the sentence is roughly right but no page cites the review.
