# 02 — Unit-lapse / geodesic / free-fall slicings, and Painlevé–Gullstrand-like slicings for several bodies

## 1. Summary

**Short answer.** No published free-fall flow for several moving point masses turned up. That means a flow with unit
lapse, zero energy, no curl, and one potential for the whole plane, solved with seams between the bodies. Every
Painlevé–Gullstrand (PG), unit-lapse or "geodesic action" slicing found is for one body, or for a stationary spacetime
whose geodesics separate, or for spherical symmetry, cosmology (FRW, LTB, irrotational dust) or warp-drive bubbles. The
multi-black-hole initial-data literature superposes Kerr–Schild, Bowen–York, Brill–Lindquist or post-Newtonian data. It
never superposes PG data, and it never uses geodesic slicing.

**The one important new find is Natário, "Newtonian limits of warp drive spacetimes"** (gr-qc/0408085, Gen. Rel. Grav.
38 (2006) 475; full text read). Natário's "Newtonian spacetime" is defined as
`g = -dt^2 + δ_ij (dx^i - v^i dt)(dx^j - v^j dt)` with `v = ∇ψ`. He shows the following:

- Its Eulerian observers fall freely under the potential `φ = -∂ψ/∂t - v²/2`, which is exactly the model's
  Bernoulli/Hamilton–Jacobi equation of step 3.2.
- `R_00 = ∇²φ` holds exactly, so `∇²φ = 4π(T_00 + γ^ij T_ij) - Λ`, which is Newton's Poisson equation with no
  approximation.
- `R_0i = 0` holds identically.
- Free particles move, to first order in their speed relative to the flow, as Newtonian particles in φ.
- He applies this to Schwarzschild (PG, `φ = -M/r`), to flat FRW and to the warp drive.

This is the general framework of steps 2.1 and 3.2 (flat space, unit lapse, gradient flow, potential from
Bernoulli). It is published, with a curvature calculation. It is cited only 9 times (INSPIRE), and the current Prior Work
page misses it. It does **not** treat several moving point masses, seams, or whether the other Einstein equations
(momentum constraint, R_ij) can hold. Step 2.2's finding that flat space fails beyond Newton is therefore not in it.

**Verdicts for the pieces in this area**

- **2.1, several bodies at rest, zero-energy curl-free flow with seams:** **partly published.** The form and the
  `φ = -∂ψ/∂t - v²/2` relation are in Natário (2006). The multi-body solution `|∇S|² = Σ 2GM_i/d_i` with seams was not
  found.
- **2.2, curved space from the Hamiltonian constraint with unit lapse:** **the equations are standard; flat-slice
  existence results are known only for spherical symmetry.** Guven & Ó Murchadha (1999) and Beig & Siddiqui (2007) cover
  it. Herrero & Morales-Lladosa (2010) show that a PG (flat) synchronization exists only where the Misner–Sharp mass is
  ≥ 0. Kerr has no flat slices (already on the page). Natário's identity `R_0i = 0` together with `R_00 = ∇²φ` shows that
  the flat gradient form can satisfy the 00 and 0i Ricci components with any harmonic φ. The obstruction therefore sits in
  R_ij and the Hamiltonian constraint. No one was found who works this out for two bodies. **Not found** as a
  multi-body result.
- **3.1–3.2, moving bodies, one potential obeying Bernoulli/HJ, unit lapse, irrotational shift:** **partly published.**
  The framework is Natário (2006), and also Bini–Geralico–Jantzen (2014) for stationary separable cases. The construction
  for moving point masses was **not found**.
- **3.3, 1PN in this slicing:** this was not the main target. The closest papers are Buchert (2023, PRD 108), which gives
  an exact Newton↔GR correspondence for irrotational dust in a flow-orthogonal (unit-lapse) foliation, and Matarrese &
  Terranova (1996, already on the page). Both are for continua, not point masses. **Partly** (cosmology only).
- **Seams and folds, free-fall slicing failing where the paths cross:** **published.**
  - Baumgarte & Shapiro (2003), §5.1, show that `∂_t K = K_ij K^ij ≥ 0` gives a coordinate singularity at `t = 3/K_0`,
    citing Smarr & York (1978).
  - Cosmological N-body general relativity (GRAMSES) rejects synchronous gauge because of shell crossing.
  - Lasky, Lun & Burston (2006) write LTB dust in generalized PG coordinates and treat shell crossings as fluid shock
    waves. This is the nearest published analogue of the model's "seams".
  - Faraoni & Vachon (2020) show that PG observers fail where the Misner–Sharp mass is negative.
  - The model's extra point, that a unit lapse with a *non-zero* shift is still geodesic slicing, so the same focusing
    applies, follows directly. Baumgarte & Shapiro treat only zero shift.

**Nearest analogue for several bodies** is the superposition of boosted Kerr–Schild data (Matzner, Huq & Shoemaker
1999; Bonning et al. 2003; Moreno, Núñez & Sarbach 2002). It adds single-hole metrics in a horizon-penetrating
slicing and then re-solves the constraints. It is not free-fall, and its lapse is not 1.

## 2. Papers considered

| Authors | Year | Title | Link | How found | Read | Relevance | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| Natário | 2004/2006 | Newtonian limits of warp drive spacetimes (GRG 38, 475) | https://arxiv.org/abs/gr-qc/0408085 | cites gr-qc/0110086 (INSPIRE) | full text | Flat slices, unit lapse, v = ∇ψ, φ = -∂ψ/∂t - v²/2. Exact R_00 = ∇²φ, R_0i = 0. Newtonian motion to first order. Examples: PG Schwarzschild, FRW, warp drive. | **close: framework of 2.1/3.2** (one body or cosmology only) |
| Natário | 2002 | Warp drive with zero expansion | https://arxiv.org/abs/gr-qc/0110086 | brief | (on page already) | Flat, unit-lapse, any shift | background (on page) |
| Natário | 2009 | Painlevé–Gullstrand coordinates for the Kerr solution | https://arxiv.org/abs/0805.0206 | brief | title/abstract | One body, spinning | background (on page) |
| Bini, Geralico, Jantzen | 2014 | Separable geodesic action slicing in stationary spacetimes | https://arxiv.org/abs/1408.5259 | brief | abstract (+ reference list) | Unit lapse, HJ action as time. Stationary and separable only. | close (on page) |
| Bini, Bittencourt, Geralico, Jantzen | 2015 | Slicing black hole spacetimes | https://arxiv.org/abs/1509.04875 | cites 1408.5259 | abstract | Catalogue of slicings for stationary black holes | background |
| MacLaurin | 2019 | Schwarzschild spacetime under generalised Gullstrand–Painlevé slicing | https://arxiv.org/abs/1911.05988 | cites 1408.5259 | abstract | Free-fall foliations of one body for any radial speed | background |
| Finch | 2012 | Coordinate families for the Schwarzschild geometry based on radial timelike geodesics | https://arxiv.org/abs/1211.4337 | cites 1408.5259 | abstract | PG, Lake–Martel–Poisson, Gautreau–Hoffmann families. One body. | background |
| Toporensky, Zaslavskii | 2025 | Generalized Lemaître time for rotating and charged black holes | https://arxiv.org/abs/2509.12485 | cites 0805.0206 | abstract | Lemaître (free-fall) time, one body | irrelevant/background |
| Baines, Berry, Simpson, Visser | 2020 | Unit-lapse versions of the Kerr spacetime | https://arxiv.org/abs/2008.03817 | cites 0805.0206 | abstract | Most general unit-lapse Kerr ("rain" geodesics) | background (one body) |
| Baines | 2021 | Unit-lapse forms of various spacetimes (thesis) | https://arxiv.org/abs/2104.10332 | cites 0805.0206 | abstract | Survey of unit-lapse forms. Single spacetimes only. | background |
| Pereira | 2026 | The Equivalence Principle and Kinematical Structure in the ADM Framework | https://arxiv.org/abs/2604.25793 | cites 0805.0206 | abstract | Shift as physical kinematics. Conceptual, one body. | background |
| Lin, Soo | 2009 | Generalized Painlevé–Gullstrand metrics | https://arxiv.org/abs/0810.2161 | INSPIRE title "Gullstrand" | abstract | Obstruction to flat PG slicing (RN, SAdS). Non-flat generalization. | background |
| Herrero, Morales-Lladosa | 2010 | Painlevé–Gullstrand synchronizations in spherical symmetry | https://arxiv.org/abs/1006.3182 | cited by 1408.5259 | abstract | Flat synchronization exists only where Misner–Sharp mass ≥ 0. Spherical only. | background (relevant to 2.2) |
| Faraoni, Vachon | 2020 | When Painlevé–Gullstrand coordinates fail | https://arxiv.org/abs/2006.10827 | INSPIRE title | abstract | PG observers stop where gravity is repulsive (negative MSH mass) | background (seams/failure) |
| Guven, Ó Murchadha | 1999 | Flat foliations of spherically symmetric geometries | https://arxiv.org/abs/gr-qc/9905014 | cited by 1408.5259 | abstract | Flat foliation can be evolved consistently, in spherical symmetry | background (2.2) |
| Beig, Siddiqui | 2007 | Uniqueness of flat spherically symmetric spacelike hypersurfaces… | https://arxiv.org/abs/1009.0586 | cited by 1408.5259 | abstract | Flat slices of static spherical spacetimes are unique | background (2.2) |
| Siddiqui | 2010 | Foliation of the Kottler–Schwarzschild–de Sitter spacetime by flat spacelike hypersurfaces | https://arxiv.org/abs/1009.6064 | cites Smarr–York | title | One body | background |
| Lasky, Lun, Burston | 2006 | Initial value formalism for dust collapse | https://arxiv.org/abs/gr-qc/0606003 | keyword (web) | abstract | Generalized PG coordinates for LTB dust. Shell crossings appear as fluid shocks. | **close analogue to seams** (spherical, dust) |
| Lasky, Lun | 2006 | Generalized Lemaître–Tolman–Bondi solutions with pressure | https://arxiv.org/abs/gr-qc/0606055 | keyword (web) | abstract (search summary) | Same, with perfect fluid and PG exterior | background |
| Buchert | 2023 | Direct correspondence between Newtonian gravitation and general relativity (PRD 108) | https://arxiv.org/abs/2306.12253 | refs of 2605.03653 | abstract | Exact GR equations for irrotational dust in a flow-orthogonal foliation, from Newton in Lagrangian form | close to 3.3 (continuum, not point masses) |
| Buchert, Frackowiak | 2026 | Novel realizations of warp drive spacetimes as solutions of GR (Universe 12) | https://arxiv.org/abs/2605.03653 | cites gr-qc/0110086 | abstract | Natário class, solutions built along geodesics, link to Newtonian/Lagrangian cosmology | background |
| Barzegar, Buchert, Vigneron | 2026 | General formalism, classification, and demystification of the current warp-drive spacetimes | https://arxiv.org/abs/2602.16495 | cites gr-qc/0408085 | abstract + keyword scan of HTML | Classifies flat/unit-lapse ("R-Warp") metrics. Thm IV.17: asymptotically flat R-Warp with shift = gradient of a harmonic function is Minkowski. Notes the PG foliation is not asymptotically flat in their sense. No several-body case. | background |
| Matarrese, Terranova | 1996 | Post-Newtonian cosmological dynamics in Lagrangian coordinates | https://arxiv.org/abs/astro-ph/9511093 | INSPIRE title search | (on page) | Synchronous-comoving 1PN for dust | close to 3.3 (on page) |
| Baumgarte, Shapiro | 2003 | Numerical relativity and compact binaries | https://arxiv.org/abs/gr-qc/0211028 | brief | full text §5.1 (text extracted) | Geodesic slicing: ∂_t K = K_ij K^ij, coordinate singularity at t = 3/K_0, observers' paths intersect. Cites Smarr & York 1978b, Shibata–Nakamura 1995, Anninos et al. 1995. | known (seams/folds) |
| Smarr, York | 1978 | Kinematical conditions in the construction of spacetime (PRD 17, 2529) | INSPIRE recid 128262 | brief | not read (no arXiv) | Origin of the geodesic-slicing critique | background, not read |
| Eardley, Smarr | 1979 | Time functions in numerical relativity: marginally bound dust collapse | INSPIRE (cites Smarr–York) | title | not read | Time functions for zero-energy dust collapse | background, not read |
| Bona, Massó | 1988 | Harmonic synchronizations of space-time | INSPIRE (cites Smarr–York) | title | not read | Slicing family that includes geodesic slicing as f = 0 | background, not read |
| Brügmann | 1996 | Adaptive mesh and geodesically sliced Schwarzschild spacetime in 3+1 | https://arxiv.org/abs/gr-qc/9608050 | INSPIRE abstract "geodesic slicing" | title | Geodesic slicing as a test case, one body | background |
| Barrera-Hinojosa, Li | 2019/2020 | GRAMSES I and II | https://arxiv.org/abs/1905.08890, https://arxiv.org/abs/2001.07968 | web search | search snippet | Synchronous gauge rejected in GR N-body because of shell crossing. CMC used instead. | known (seams) |
| Matzner, Huq, Shoemaker | 1999 | Initial data and coordinates for multiple black hole systems | https://arxiv.org/abs/gr-qc/9805023 | brief | (on page) | Superposed boosted Kerr–Schild | nearest multi-body analogue (on page) |
| Bonning, Marronetti, Neilsen, Matzner | 2003 | Physics and initial data for multiple black hole spacetimes | https://arxiv.org/abs/gr-qc/0305071 | cites gr-qc/9805023 | abstract | Conformal Kerr–Schild binaries | background |
| Moreno, Núñez, Sarbach | 2002 | Kerr–Schild type initial data for two Kerr black holes | https://arxiv.org/abs/gr-qc/0205060 | cites gr-qc/9805023 | abstract | Superposing spinning Kerr–Schild holes | background |
| Rácz, Winicour | 2015 | Black hole initial data without elliptic equations | https://arxiv.org/abs/1502.06884 | cites gr-qc/9805023 | abstract | Non-elliptic constraint solving, possible multi-hole extension | background |
| Combi et al. | 2021 | Superposed metric for spinning black hole binaries approaching merger | https://arxiv.org/abs/2103.15707 | cites gr-qc/9805023 | title | Superposed boosted metrics for a binary (not unit lapse) | background |
| Mädler, Winicour | 2017 | Boosted Schwarzschild metrics from a Kerr–Schild perspective | https://arxiv.org/abs/1708.08774 | cites gr-qc/9805023 | title | One moving body | background |
| Volovik | 2022 | Macroscopic quantum tunneling: from quantum vortices to black holes and universe | https://arxiv.org/abs/2108.00419 | INSPIRE fulltext "PG" + "two black holes" | abstract | Uses PG for thermodynamics. No two-body flow. | irrelevant |
| Wang, Braunstein | 2026 | Horizon entropy does not by itself determine a force between black holes | https://arxiv.org/abs/2610.31690 | fulltext "unit lapse"+"binary" | abstract | Brill–Lindquist horizons, no flow | irrelevant |
| Booth, Hennigar, Mondal / Hennigar et al. | 2020/2021 | MOTS in Schwarzschild (extreme mass-ratio mergers) / interior MOTS | https://arxiv.org/abs/2005.05350, https://arxiv.org/abs/2111.09373 | INSPIRE/arXiv abstract "Gullstrand" + "multiple"/"binary" | title | PG used as coordinates for a single hole | irrelevant |
| Lobo & Visser; Santiago, Schuster & Visser; Bobrick & Martire; Fell & Heisenberg; etc. | 2004–2026 | Warp-drive papers citing Natário 2002 (84 in all) | INSPIRE `refersto:recid:564624` | cites gr-qc/0110086 | titles | All single-bubble warp drives. None use flat slices with a shift built from several gravitating sources. | irrelevant |

## 3. What was searched

**Citation lists followed (INSPIRE; note that `refersto:arxiv:` returns junk, so `refersto:recid:` was used):**

- Bini–Geralico–Jantzen 1408.5259 (recid 1311980): 10 citing papers, all titles scanned (mostly Bini's own). 21
  references scanned.
- Natário Kerr PG 0805.0206 (784884): 30 citing papers, all titles scanned.
- Natário warp drive gr-qc/0110086 (564624): 84 citing papers, all titles scanned.
- Natário Newtonian limits gr-qc/0408085 (657362): 9 citing papers, all scanned. Found through the warp-drive list.
- Smarr & York 1978 (128262): 311 citing papers. Titles were filtered for geodesic, synchronous, free-fall, binary,
  multi, Painlevé, lapse, slicing, foliation, caustic.
- Matzner, Huq & Shoemaker gr-qc/9805023 (470208): 102 citing papers, all titles scanned.
- Reference lists of Barzegar–Buchert–Vigneron (2602.16495) and Buchert–Frackowiak (2605.03653), filtered for
  Newton, Lagrangian, synchronous and dust.

**Keyword searches:**

- INSPIRE titles containing "Gullstrand": all 43 scanned.
- INSPIRE `abstracts.value`:
  - "unit lapse" (16 results)
  - "geodesic slicing" (4)
  - "Gullstrand" with "initial data" (3), "binary" (0), "post-Newtonian" (0), "two black holes" (0), "multiple" (1)
  - "Hamilton-Jacobi" with "slicing" (4)
  - "Lemaitre" with "binary" (3)
- INSPIRE `fulltext`:
  - "boosted Painleve" (0)
  - PG + "binary black hole" + "initial data" (13)
  - PG + "Brill-Lindquist" (1)
  - PG + "Majumdar-Papapetrou" (0)
  - PG + "two black holes" (11)
  - PG + "multiple black holes" (1)
  - "geodesic slicing" + "binary" (76, titles scanned)
  - PG + "post-Newtonian" + "point masses" (2)
  - "unit lapse" + "binary" + "post-Newtonian" (14)
  - PG + "Einstein-Infeld-Hoffmann" (0)
- INSPIRE titles: synchronous / comoving gauge / Lagrangian coordinates with post-Newtonian (1: Matarrese–Terranova).
- arXiv API: `abs:Painleve AND abs:binary` and `abs:Gullstrand AND abs:binary` both gave only irrelevant results.
- Web search:
  - PG binary superposition unit lapse
  - geodesic/synchronous gauge N-body post-Newtonian
  - Lasky–Lun generalized LTB PG

**Could not access:**

- The arXiv API and Semantic Scholar rate-limited most queries (HTTP 429 or empty responses), so the Semantic Scholar
  citation lists were not used. INSPIRE was used instead.
- Smarr & York 1978, Eardley & Smarr 1979, Bona & Massó 1988, Alcubierre's and Baumgarte & Shapiro's books: no arXiv
  versions, not read.
- Nurowski, Schücking & Trautman (1999) is cited by Natário as giving "more examples of Newtonian cosmological solutions".
  It is not in INSPIRE and was not found.
