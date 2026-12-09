# 06 – Spinning bodies (swirl) and gravitational waves (flow through flat space)

Searcher's slice: (A) step 1.3 and step 4.2, spin and frame dragging as a swirl in the flow; (B) Part 5, a
gravitational wave as a shearing flow through flat space. Searched 2026-12-09.

## 1. Summary

**(A) Spin as a swirl.**

- The one-body swirl `u_swirl = 2G J x r / c^2 r^3` with unit lapse and flat slices is exactly the Painlevé–Gullstrand
  Lense–Thirring metric of Baines, Berry, Simpson and Visser ([2006.14258](https://arxiv.org/abs/2006.14258)). Their
  metric is `ds^2 = -dt^2 + δ_ij (dx^i - v^i dt)(dx^j - v^j dt)`, with `v^φ = 2J/r^3` (full text checked). They note
  that it is not vacuum at O(J^2): the Ricci scalar is `R = 18 J^2 sin^2θ / r^6`. Their five follow-ups and Baines's
  thesis ([2104.10332](https://arxiv.org/abs/2104.10332)) cover only **one** body: Killing tensor, geodesics,
  constant-r orbits, unit-lapse Kerr, Darboux no-go and three-function Kerr. None of the 43 INSPIRE papers citing
  2006.14258 treats several bodies, moving spinning bodies, or binaries.
- **Several spinning bodies.** No paper was found that writes frame dragging for several moving spinning bodies as a
  swirl in a unit-lapse, flat-slice flow. The closest construction is the **Bowen–York** extrinsic curvature
  (Bowen & York 1980, read via Cook's review [gr-qc/0007085](https://arxiv.org/abs/gr-qc/0007085), §3.1). Its spin
  part comes from the vector `V = (n x S)/r^2`, which is the model's swirl up to sign and factor, and its
  momentum part from `-(7P + n(n·P))/4r`. Bowen–York says explicitly that the momentum constraint is linear, so the
  spin and momentum terms of any number of bodies add. That is the model's step 4.2 structure. Bowen–York differs
  in three ways: it is initial data only, the slice is maximal (K = 0) and conformally flat rather than flat, and the
  lapse is not 1. So step 4.2's swirl for several bodies is *partly published*: the additive spin term in K_ij is
  standard numerical-relativity initial data, but the flat, unit-lapse "flow" version used for dynamics was not
  found.
- **Fluid-dragging language.** Costa and Natário, [Frame-dragging: meaning, myths, and misconceptions](https://arxiv.org/abs/2109.14641)
  (2021, full text read), call the "fluid dragging / whirlpool" analogy a widespread myth (§5). Their argument is
  that only the zero-angular-momentum observers and the compass of inertia are dragged, never bodies, and that
  gravitomagnetic forces are perpendicular to velocity. In binaries the dragging can even act *opposite* to the
  "body-dragging" picture (§5, "bobbings"). The model's swirl is the zero-angular-momentum observers' flow, which
  fits their "first level" of frame dragging. Even so, the pages should not suggest that the swirl carries bodies
  round. They cite Rindler, "The case against space dragging" (Phys. Lett. A 233, 25, 1997), which was not opened.
- Gravitomagnetism as vorticity (Costa–Natário 2014, Herrera et al. 2006, Ruggiero–Astesiano 2023, the
  Nichols/Thorne "frame-drag vortexes") is the vorticity of an *observer congruence*, or the magnetic part of the
  Weyl tensor. None of them writes it as the curl of a flow through flat space.

**(B) A wave as a flow.**

- The flow `u = ½ ḣ_ij X^j` is the standard velocity of free test masses in proper-distance coordinates. For
  example, Flanagan and Hughes ([gr-qc/0501041](https://arxiv.org/abs/gr-qc/0501041), eqs. for the local proper
  reference frame) give `d²L/dt² = ½ ḧ L` and `δL = ½ h L`. The Fermi / local-Lorentz frame is a *different* form,
  though. Its lapse is not 1 (`g_00 = -1 - R_0i0j x^i x^j`, Rakhmanov [gr-qc/0406009](https://arxiv.org/abs/gr-qc/0406009)
  App. A, read). The model's form has unit lapse, flat slices and a shear shift: TT time with rescaled spatial
  coordinates. No paper was found that writes this as a Painlevé–Gullstrand form.
- The nearest paper is Jaén and Molina 2017 ([1611.08090](https://arxiv.org/abs/1611.08090), full TeX read). They
  try to put a linear plane wave (the cross mode, with its full z-dependence) into Painlevé–Gullstrand form. They
  find that flat slices **cannot** hold it. They have to add a sixth potential σ, giving the spatial metric
  `δ_ij − σ_,i σ_,j` ("we will lose the flat space slicing property"). Their time coordinate is also not the
  free-fall time: it is shifted by an amount of order √h. This is the same obstruction as Part 5's "wave across the
  plane needs space's own metric" (model 5.A fails), reached by a different route. Jaén 2018
  ([1807.06344](https://arxiv.org/abs/1807.06344)) builds Fermi-rigid coordinates on that basis.
- Verdict for Part 5: *partly published*. The ingredients are standard (TT gauge, which is already synchronous, and
  the test-mass velocity ½ḣL), and Jaén–Molina found the "flat slices can't hold a travelling wave" result for the
  full wave. Not found: Part 5's explicit unit-lapse "shear flow in flat space" form for the wave through the plane,
  and its γ = δ + a(nm+mn) + a² nn for the wave across the plane.
- Caveat for Part 5's word "exactly". With flat slices and unit lapse, the Hamiltonian constraint gives
  16πρ = K² − K_ijK^ij. For a pure shear `K = 0`, so ρ = −ḣ²/32π < 0 at second order in h. This is the warp-drive
  result: Natário 2002, and Santiago–Schuster–Visser [2105.03079](https://arxiv.org/abs/2105.03079). So the flat-flow
  wave is exact only to first order in h. That is consistent with the page's "to first order in h", but not with an
  unqualified "exactly".

**Verdicts by piece**

| Piece | Verdict | Reason |
| --- | --- | --- |
| 1.3 spinning body's twist (Kerr river) | Already published | Doran 2000, Natário 2009, Hamilton–Lisle; Visser–Liberati 2022 catalogue what is and isn't possible. Nothing new found that changes this. |
| 4.2 swirl, one body, flat + unit lapse | Already published | Baines–Berry–Simpson–Visser 2021, the same metric (flow `2J/r^3` in φ). |
| 4.2 swirl for several moving spinning bodies in a flat unit-lapse flow | Partly published | Bowen–York's additive spin and momentum terms in K_ij for many bodies (conformally flat, maximal, initial data only). No flat, unit-lapse, dynamical version was found. |
| Part 5, wave through the plane as a shear flow in flat space, unit lapse | Partly published / not found as such | The test-mass velocity ½ḣL is textbook. The unit-lapse, flat-slice metric form was not found. |
| Part 5, wave across the plane needs a spatial-metric term | Partly published | Jaén–Molina 2017 find that flat slicing fails for the full wave and add a σ term to the spatial metric. Their construction and time coordinate differ. |

## 2. Papers considered

| Authors | Year | Title | Link | How found | Read | Relevance | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Baines, Berry, Simpson, Visser | 2021 | Painlevé–Gullstrand form of the Lense–Thirring spacetime | [2006.14258](https://arxiv.org/abs/2006.14258) | brief | full text (TeX, grep of metric and curvature) | One-body swirl, flat slices, unit lapse; `R = 18J²sin²θ/r⁶` | same as 4.2 (one body) |
| Baines, Berry, Simpson, Visser | 2021 | Unit-lapse versions of the Kerr spacetime | [2008.03817](https://arxiv.org/abs/2008.03817) | cites 2006.14258 | abstract | Most general unit-lapse Kerr; one body | background to 1.3 |
| Baines, Berry, Simpson, Visser | 2021 | Darboux diagonalization of the spatial 3-metric in Kerr | [2009.01397](https://arxiv.org/abs/2009.01397) | cites 2006.14258 | abstract | No-go for diagonal plus unit lapse plus axial symmetry | background to 1.3 |
| Baines, Berry, Simpson, Visser | 2021 | Killing tensor and Carter constant for PG Lense–Thirring | [2110.01814](https://arxiv.org/abs/2110.01814) | cites 2006.14258 | abstract | Separability; one body | background |
| Baines, Berry, Simpson, Visser | 2022 | Geodesics for the PG form of Lense–Thirring | [2112.05228](https://arxiv.org/abs/2112.05228) | cites 2006.14258 | abstract | Geodesics; one body | background |
| Baines, Berry, Simpson, Visser | 2022 | Constant-r geodesics in the PG form of Lense–Thirring | [2202.09010](https://arxiv.org/abs/2202.09010) | cites 2006.14258 | abstract | Off-equatorial orbits, precession and nutation (the model does not run these) | background |
| Baines, Visser | 2023 | Killing horizons and surface gravities for a three-function generalization of Kerr | [2303.07380](https://arxiv.org/abs/2303.07380) | cites 2006.14258 | abstract | Kerr mimickers | irrelevant |
| Baines | 2021 | Unit-lapse forms of various spacetimes (thesis) | [2104.10332](https://arxiv.org/abs/2104.10332) | cites 2006.14258 | abstract | Review of unit-lapse forms | background |
| Baines, Visser | 2022 | Physically motivated ansatz for the Kerr spacetime | [2207.09034](https://arxiv.org/abs/2207.09034) | cites 2006.14258 | abstract | Tetrad ansatz for Kerr | background |
| Visser, Liberati | 2022 | Painlevé–Gullstrand coordinates versus Kerr spacetime geometry | [2210.11057](https://arxiv.org/abs/2210.11057) | brief | abstract, grep of TeX | Strong and weak PG for Kerr; unit lapse plus unimodular 3-metric is the best achievable; vorticity of Doran flow "messy" | background to 1.3 (already on the page) |
| Doran | 2000 | A new form of the Kerr solution | [gr-qc/9910099](https://arxiv.org/abs/gr-qc/9910099) | brief | abstract | Free-fall time for Kerr | same as 1.3 (already on the page) |
| Natário | 2009 | Painlevé–Gullstrand coordinates for the Kerr solution | [0805.0206](https://arxiv.org/abs/0805.0206) | brief | abstract | Zero-angular-momentum observers dropped from infinity; flow on curved 3-space; acceleration not along the flow | same as 1.3 (already on the page) |
| Gray, Kubizňák | 2022 | Slowly rotating black holes with exact Killing tensor symmetries | [2110.14671](https://arxiv.org/abs/2110.14671) | cites 2006.14258 | abstract | Generalized Lense–Thirring in PG form; one body | background |
| Gray, Hennigar, Kubizňák, Mann | 2022 | Generalized Lense–Thirring metrics | [2112.07649](https://arxiv.org/abs/2112.07649) | cites 2006.14258 | abstract | PG-form slow rotation, higher dimensions; one body | background |
| Hobson | 2023 | New form of the Kerr–Newman solution | [2211.10394](https://arxiv.org/abs/2211.10394) | cites Doran and Natário | abstract | Doran-like free-fall time for Kerr–Newman | background |
| Khatsymovsky | 2021 | On the Kerr metric in a synchronous reference frame | [2101.07147](https://arxiv.org/abs/2101.07147) | cites Doran | abstract | Lemaître-type synchronous Kerr | background |
| Costa, Natário | 2021 | Frame-dragging: meaning, myths, and misconceptions | [2109.14641](https://arxiv.org/abs/2109.14641) | keyword (Costa–Natário) | full text (TeX, §§2, 5, conclusions, App.) | Three "levels" of dragging; the fluid/whirlpool analogy is a myth; binaries "bob" against the naive picture; the 1PN spinning-binary metric in the appendix is harmonic gauge | close (caution on swirl language for 4.2) |
| Costa, Natário | 2014 | Gravito-electromagnetic analogies | [1207.0465](https://arxiv.org/abs/1207.0465) | keyword | abstract | 1+3 inertial fields: gravitomagnetic field = observer vorticity | background |
| Herrera, González, Pachón, Rueda | 2006 | Frame dragging, vorticity and electromagnetic fields in axially symmetric stationary spacetimes | [gr-qc/0602040](https://arxiv.org/abs/gr-qc/0602040) | keyword "frame dragging vorticity" | abstract | Vorticity of a congruence, not a flow | background |
| Ruggiero, Tartaglia | 2002 | Gravitomagnetic effects | [gr-qc/0207065](https://arxiv.org/abs/gr-qc/0207065) | brief | title | Standard gravitomagnetism review | background |
| Ruggiero, Astesiano | 2023 | A tale of analogies: a review on gravitomagnetic effects | [2304.02167](https://arxiv.org/abs/2304.02167) | keyword | abstract | Review of gravitomagnetic splittings | background |
| Nichols, Owen, Zhang, Zimmerman et al. | 2011 | Frame-drag vortexes and tidal tendexes I | [1108.5486](https://arxiv.org/abs/1108.5486) | keyword "vortex" | abstract | Frame-drag "vortexes" for weak-gravity sources, including spinning bodies and binaries; these are curvature (magnetic Weyl) lines, not a flow | background |
| Owen et al. | 2011 | Frame-dragging vortexes and tidal tendexes attached to colliding black holes | [1012.4869](https://arxiv.org/abs/1012.4869) | keyword | title | As above, for binary black holes | background |
| Bowen, York | 1980 | Time-asymmetric initial data for black holes and black hole collisions | [doi:10.1103/PhysRevD.21.2047](https://doi.org/10.1103/PhysRevD.21.2047) | own knowledge, confirmed via Cook | not read (paywalled); content read in Cook's review | Spin term `V = n×S/r²` in K_ij; linear, so bodies add | close to 4.2 (several bodies) |
| Cook | 2000 | Initial data for numerical relativity | [gr-qc/0007085](https://arxiv.org/abs/gr-qc/0007085) | cites Doran | full text of the Bowen–York section | States the Bowen–York solution and that "we can add any number" of them | close to 4.2 (several bodies) |
| Caudill, Cook, Grigsby, Pfeiffer | 2006 | Circular orbits and spin in black-hole initial data | [gr-qc/0605053](https://arxiv.org/abs/gr-qc/0605053) | cites Doran | abstract | Spinning-binary initial data | background |
| Bini, Geralico, Jantzen | 2014 | Separable geodesic action slicing in stationary spacetimes | [1408.5259](https://arxiv.org/abs/1408.5259) | cites Natário | already on the page | Unit-lapse slicing for stationary spacetimes, Doran included | background |
| Jaén, Molina | 2017 | Rigid covariance as a natural extension of PG space-times: gravitational waves | [1611.08090](https://arxiv.org/abs/1611.08090) | INSPIRE author search; brief | full text (TeX) | Plane wave (× mode, full z-dependence) cannot be put into flat-slice PG form; needs spatial metric `δ − dσ dσ`; time coordinate shifted at O(√h) | close to Part 5 (same obstruction as 5.A) |
| Jaén | 2018 | Rigid covariance, equivalence principle and Fermi rigid coordinates: gravitational waves | [1807.06344](https://arxiv.org/abs/1807.06344) | brief | TeX skimmed (section structure) | Fermi-rigid coordinates built on the 2017 paper | close (already on the page) |
| Jaén, Talavera | 2021 | New design of gravitational wave detectors | [1912.01304](https://arxiv.org/abs/1912.01304) | cites 1807.06344 | abstract | Detector proposal from rigid coordinates | background |
| Deriglazov | 2026 | Dynamics of a relativistic discrete body: rigidity conditions… | [2605.11411](https://arxiv.org/abs/2605.11411) | cites 1807.06344 | title | Relativistic rigidity | irrelevant |
| Jaén, Molina | 2013 / 2015 | Rigid motions and generalized Newtonian gravitation; On the meaning of PG synchronization | [1210.1137](https://arxiv.org/abs/1210.1137), [1505.01291](https://arxiv.org/abs/1505.01291) | author search | abstract | Newtonian gravity as a velocity field (already on the page) | background |
| Rakhmanov | 2005 | Response of test masses to gravitational waves in the local Lorentz gauge | [gr-qc/0406009](https://arxiv.org/abs/gr-qc/0406009) | keyword | full text, App. A (via ar5iv) | Local-Lorentz metric `g_00 = −1 − 2Φ`, `Φ = −¼ ḧ (x²−y²)`; not unit lapse; TT→local transformation `x̄ = x − ½hx` | background (a different form from Part 5's) |
| Rakhmanov | 2014 | Fermi-normal, optical, and wave-synchronous coordinates for a plane GW | [1409.4648](https://arxiv.org/abs/1409.4648) | keyword | abstract | Exact long-range Fermi coordinates; "wave-synchronous" coordinates | background |
| Flanagan, Hughes | 2005 | The basics of gravitational wave theory | [gr-qc/0501041](https://arxiv.org/abs/gr-qc/0501041) | keyword | full text §5 (proper reference frame) | `d²L/dt² = ½ḧL` and `δL = ½hL`: test masses move at ½ḣL in proper distance, which is Part 5's flow velocity | background (the ingredient is standard) |
| Ruggiero | 2021 | Gravitational waves physics using Fermi coordinates: a new teaching perspective (AJP) | [2101.06746](https://arxiv.org/abs/2101.06746) | web search | abstract | Gravito-electromagnetic picture of a GW in Fermi coordinates for students: the nearest popular-level "the wave acts by forces" account | background |
| Lasenby | 2019 | Geometric Algebra, gravity and gravitational waves | [1912.05960](https://arxiv.org/abs/1912.05960) | cites Doran | abstract, TeX grep | Black holes in the "Newtonian" (PG) gauge, but plane waves in a Brinkmann-type gauge; velocity memory | background |
| Santiago, Schuster, Visser | 2022 | Generic warp drives violate the null energy condition | [2105.03079](https://arxiv.org/abs/2105.03079) | own knowledge, checked | abstract | Flat-slice, unit-lapse ("Natário") form: energy density `(K² − K_ijK^ij)/16π`, negative for shear | background (second-order caveat for Part 5) |
| Datta | 2018 | Acoustic analog of gravitational wave | [1804.02182](https://arxiv.org/abs/1804.02182) | web search | abstract | Acoustic metric at second order resembles a GW metric (longitudinal) | irrelevant |
| Coviello | 2024 | Gravitational waves and black hole perturbations in acoustic analogues (MSc thesis) | [2409.15403](https://arxiv.org/abs/2409.15403) | web search | abstract | GW-like perturbation of a BEC acoustic metric | irrelevant |
| Pereira | 2026 | The equivalence principle and kinematical structure in the ADM framework | [2604.25793](https://arxiv.org/abs/2604.25793) | cites Natário | abstract | Shift as physical kinematics, equivalence principle; no spin or waves | background |
| Lobo | 2026 | Intrinsic spatial-strain shortcuts in general relativity | [2610.09143](https://arxiv.org/abs/2610.09143) | cites Visser–Liberati | abstract | Ultrastatic strain corridors | irrelevant |
| Garza, Kabat, Van Gelder | 2018 | Fluid analogs for rotating black holes | [1802.08306](https://arxiv.org/abs/1802.08306) | cites Doran and Natário | title | Analogue Kerr | background (Part 6) |
| Visser, Weinfurtner | 2005 | Vortex geometry for the equatorial slice of the Kerr black hole | [gr-qc/0409014](https://arxiv.org/abs/gr-qc/0409014) | cites Doran | title | Kerr equator as an acoustic vortex | background (1.3, analogue) |
| Rindler | 1997 | The case against space dragging | [doi:10.1016/S0375-9601(97)00421-0](https://doi.org/10.1016/S0375-9601(97)00421-0) | cited by Costa–Natário | not read | Linearized theory: gravitomagnetic forces are not viscous dragging | background (caution) |

Titles of the other citing papers were scanned and judged irrelevant: photon rings, shadows, regular black holes,
neutrino oscillations, Killing tensors, tunnelling and the like.

## 3. What was searched

- INSPIRE `refersto:recid` (citing papers, all titles scanned):
  - Baines et al. 2006.14258: 43.
  - Unit-lapse Kerr 2008.03817: 23.
  - Constant-r 2202.09010: 15.
  - Geodesics 2112.05228: 15.
  - Killing tensor 2110.01814: 33.
  - Three-function Kerr 2303.07380: 22.
  - Darboux 2009.01397: 19.
  - Visser–Liberati 2210.11057: 8.
  - Baines thesis 2104.10332: 2.
  - Doran gr-qc/9910099: 142.
  - Natário 0805.0206: 30.
  - Hamilton–Lisle gr-qc/0411060: 137 (fetched; filtered by keyword).
  - Jaén 1807.06344: 2.
  - Jaén–Molina 1611.08090: 1.
- INSPIRE keyword searches:
  - `t painleve and t gravitational wave` (0 results); with "plane wave", only Jaén–Molina 2017.
  - `t "river model"` (3 results).
  - Abstracts containing "Painleve-Gullstrand" and "gravitational waves" (2 results, both irrelevant).
  - `t "unit lapse"` (2 results).
  - PG or synchronous with post-Newtonian, spinning, binary or n-body (0 relevant).
  - Gravitomagnetism or frame dragging with vorticity, vortex, fluid, swirl or flow (5 results).
  - "frame-drag vortexes" (4 results).
  - "local Lorentz gauge", "proper detector frame", Fermi with gravitational wave.
  - Author lists for Jaén, Costa–Natário and Ruggiero.
- Web searches:
  - The TT-to-proper-distance shift `g_0i = ½ ḣ_ij x^j` with unit lapse.
  - "gravitational wave velocity field shear flow Painlevé".
  - "river model gravitational waves".
  - Analogue GW in acoustic metrics.
  - "flat spatial slices" plane-wave shift (extended mode).
  - None found a unit-lapse, flat-slice shear-flow form of a GW other than Jaén–Molina's attempt.
- Full text read from the arXiv TeX sources or ar5iv: Jaén–Molina 2017, Jaén 2018 (skimmed), Costa–Natário 2021,
  Cook 2000 (Bowen–York section), Flanagan–Hughes 2005 (proper reference frame), Rakhmanov 2005 (App. A), Baines et
  al. 2021 (grep), Visser–Liberati 2022 (grep) and Lasenby 2019 (grep).
- Could not access:
  - Semantic Scholar (HTTP 429 rate limit), so no cross-check of citation lists.
  - The arXiv API query endpoint intermittently returned nothing, so INSPIRE was used for metadata instead.
  - Bowen & York 1980, Rindler 1997 and Schiff 1960: paywalled, not opened.
  - Maggiore's textbook and Manasse–Misner 1963: not opened.
  - Kerr–Schild plane-wave literature: not searched beyond the Lasenby check, because pp-waves are null Kerr–Schild,
    not a timelike flow.
