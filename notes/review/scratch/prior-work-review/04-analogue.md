# 04. Analogue gravity, and Hawking radiation from a flow

## 1. Summary

The area is mature and well mapped by Barceló, Liberati and Visser's Living Review, "Analogue gravity"
([gr-qc/0505065](https://arxiv.org/abs/gr-qc/0505065), v3 = the 2011 update, read in full text for the sections
named below). Closest papers, piece by piece:

- **Part 6, the temperature from the flow's gradient at the horizon: already published, in this exact form.**
  Visser, [Acoustic black holes](https://arxiv.org/abs/gr-qc/9712010) (1998), gives the acoustic surface gravity
  as the normal derivative g_H = c ∂(c − v)/∂n at the horizon (Unruh 1981 had it for constant c, which is Part 6's
  |dv/dx|), and shows the sink flow's acoustic metric is conformal to Painlevé–Gullstrand Schwarzschild (sec. 7).
  Visser, [Essential and inessential features of Hawking radiation](https://arxiv.org/abs/hep-th/0106111) (2001),
  goes further: he writes general relativity's spherical metric in Painlevé–Gullstrand form with a flow v(r,t),
  defines g_H = c d(c − |v|)/dr, and derives Hawking's flux from the outgoing modes peeling off the horizon, with
  the explicit point that the Einstein equations are not needed. Barceló, Liberati, Sonego and Visser,
  [Minimal conditions for the existence of a Hawking-like flux](https://arxiv.org/abs/1011.5593) (2011), show the
  temperature is set by the exponential "peeling" of outgoing null rays, which is what Part 6's horizon-peeling
  run measures. Living Review sec. 2.4.2, 2.4.5 and 5.1.5 restate all three. Part 6's numerical demonstration
  (rays peeling at 0.49997 c/r_s against 0.5) is a check, not new content. Its second route, the Unruh
  temperature of a static clock red-shifted to infinity giving g = u du/dr, is textbook (Tolman factor times
  local acceleration = κ); the identity g = u du/dr is just the convective acceleration of the inflow.
- **Painlevé–Gullstrand form of acoustic metrics (pieces 1.1–1.2 background): published.** Visser 1998 sec. 7;
  Living Review 2.4.5; Fischer and Visser [cond-mat/0205139](https://arxiv.org/abs/cond-mat/0205139); Volovik's
  [PG black hole in a ³He-A film](https://arxiv.org/abs/gr-qc/9901077). Caveat stated by Visser: an acoustic metric
  can only be conformal to PG Schwarzschild, because the fluid's continuity equation forbids ρ = const with
  v = √(2GM/r).
- **Rotating flows / Kerr (piece 1.3): published, as an analogy for the equatorial slice only.** Draining
  bathtub (Visser 1998; Living Review 2.4.3); Visser and Weinfurtner,
  [Vortex geometry for the equatorial slice of Kerr](https://arxiv.org/abs/gr-qc/0409014): only the equatorial
  slice of Kerr can be put in acoustic (vortex) form, not the whole spacetime.
- **Several bodies: partly, and only in a different sense.** Three lines of work treat more than one analogue
  hole. (i) Assumpcao, Cardoso, Ishibashi and Richartz, [Black hole binaries](https://arxiv.org/abs/1806.07909)
  (2018): a static 2D "double sink" flow, the two sinks' velocity potentials simply added (exact for incompressible
  potential flow), as a toy binary; a common horizon forms when the sinks are within a critical separation. The
  holes are fixed and do not attract; adding the flows is the rule step 2.1 rejects for gravity. (ii) Solnyshkov
  and others, [Towards analogue black hole merger](https://arxiv.org/abs/2309.06269) (2023) and
  [Analogue black hole merger in a polariton condensate](https://arxiv.org/abs/2603.01664) (2026): vortices with
  inflow in a lossy polariton fluid are moving analogue Kerr holes that attract, obey a modified Kepler third law,
  radiate and inspiral; four or more vortices can form a common horizon. The attraction is a condensate
  interaction falling faster than Newton's law, not Newtonian or Einsteinian gravity. (iii) An APS DFD 2017 abstract
  (El Fakhri and others) likening a merger to two colliding point vortices, abstract truncated. None builds the
  combined free-fall flow of several gravitating masses, none uses |grad S|² = Σ 2GM_i/d_i, and none compares with
  the 1PN/EIH motion.
- **"Gravity is such a flow" readings: proposed as emergent-gravity programmes, but they find the dynamics is not
  Einstein's.** Barceló, Visser and Liberati, [Einstein gravity as an emergent phenomenon?](https://arxiv.org/abs/gr-qc/0106002);
  Living Review 7.7–7.8 (Volovik's ³He route fails because the Lorentz scale is below the bosonisation scale, so
  the "gravity" is fluid-mechanical, not Einstein); Girelli, Liberati and Sindoni (BEC "gravity" is a short-range
  modified Poisson equation); Sindoni, [multi-BEC Newtonian gravity?](https://arxiv.org/abs/1011.4411); Milgrom,
  [Massive particles in acoustic space-times](https://arxiv.org/abs/gr-qc/0601034) (particles as perturbations of a
  potential flow obey the weak equivalence principle, passive gravity only); Simula,
  [Gravitational vortex mass in a superfluid](https://arxiv.org/abs/2001.03302); Mei,
  [Towards a possible fluid flow underlying Kerr](https://arxiv.org/abs/1104.3728); Jacobson,
  [the substance of the space-time river](https://arxiv.org/abs/hep-th/0001085). None of them treats gravitating
  bodies' own space as a flow whose sources are the bodies and then tests it against Solar System data.

Bottom line: Part 6 restates published results (Unruh 1981; Visser 1998, 2001; Barceló et al. 2011); the existing
Prior Work row is right, and could add Visser 2001 and the peeling paper as the closest match. No analogue-gravity
paper found treats several *gravitating* bodies as one flow of space; the analogue "binaries" are added sink flows
or attracting vortices in a condensate.

## 2. Papers considered

| Authors | Year | Title | Link | How found | Read | Relevance | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Unruh | 1981 | Experimental black-hole evaporation? | [doi](https://doi.org/10.1103/PhysRevLett.46.1351) | brief | not read (content via Visser 1998 and Living Review) | sonic horizon, T from dv/dx | same as Part 6 |
| Visser | 1998 | Acoustic black holes: horizons, ergospheres and Hawking radiation | [gr-qc/9712010](https://arxiv.org/abs/gr-qc/9712010) | brief | full text (sec. 7, surface gravity) | g_H = c ∂(c−v)/∂n; sink metric conformal to PG | same as Part 6 |
| Barceló, Liberati, Visser | 2005/2011 | Analogue gravity (Living Review) | [gr-qc/0505065](https://arxiv.org/abs/gr-qc/0505065) | brief | full text: 2.4.2–2.4.5, 5.1.5, 5.2.4, 7.1–7.8 | map of field; PG, vortex, surface gravity, emergent gravity | background; same as Part 6 |
| Visser | 2001 | Essential and inessential features of Hawking radiation | [hep-th/0106111](https://arxiv.org/abs/hep-th/0106111) | cites/cited near Visser 1998 | full text sec. 1–3 | GR in PG form with flow v; g_H = c d(c−|v|)/dr; no Einstein eqs needed | same as Part 6 (closest) |
| Barceló, Liberati, Sonego, Visser | 2011 | Minimal conditions for the existence of a Hawking-like flux | [1011.5593](https://arxiv.org/abs/1011.5593) | Living Review ref [42]; INSPIRE "peeling" | full text (abstract, discussion) | temperature from exponential peeling of outgoing rays | same as Part 6's peeling run |
| Barceló, Liberati, Sonego, Visser | 2010 | Hawking-like radiation from evolving black holes and compact horizonless objects | [1011.5911](https://arxiv.org/abs/1011.5911) | Living Review ref [41] | title | peeling surface gravity | background |
| Parikh, Wilczek | 2000 | Hawking radiation as tunneling | [hep-th/9907001](https://arxiv.org/abs/hep-th/9907001) | brief | full text | tunnelling in Painlevé coordinates | background to Part 6 (already on page) |
| Hamilton, Lisle | 2008 | The river model of black holes | [gr-qc/0411060](https://arxiv.org/abs/gr-qc/0411060) | cites Visser 1998 | full text grep | river picture; no Hawking-temperature-from-gradient statement found | background |
| Fischer, Visser | 2002 | Space-time curvature experienced by quasiparticles in the PG effective geometry | [cond-mat/0205139](https://arxiv.org/abs/cond-mat/0205139) | cites Visser 1998 | abstract | PG acoustic geometry, vortex, shear flows | background |
| Volovik | 1999 | Simulation of Painlevé–Gullstrand black hole in thin ³He-A film | [gr-qc/9901077](https://arxiv.org/abs/gr-qc/9901077) | cites Visser 1998 | abstract | PG horizon and Hawking radiation in superfluid | background |
| Visser, Weinfurtner | 2005 | Vortex geometry for the equatorial slice of the Kerr black hole | [gr-qc/0409014](https://arxiv.org/abs/gr-qc/0409014) | cites both | abstract | only Kerr's equatorial slice is acoustic | close to 1.3 (one body) |
| Patrick | 2020 | On the analogy between black holes and bathtub vortices (thesis) | [2009.02133](https://arxiv.org/abs/2009.02133) | cites both | abstract | draining bathtub as rotating BH | background |
| Assumpcao, Cardoso, Ishibashi, Richartz | 2018 | Black hole binaries: ergoregions, photon surfaces, wave scattering, and quasinormal modes | [1806.07909](https://arxiv.org/abs/1806.07909) | cites both; INSPIRE "double sink" | full text sec. I, III | static double-sink flow (potentials added) as analogue binary; common horizon if a ≤ 1 | close to 2.1 in form; differs (added flows, no dynamics) |
| Solnyshkov, Septembre and others | 2023 | Towards analogue black hole merger | [2309.06269](https://arxiv.org/abs/2309.06269) | cites both | full text grep | moving vortex "Kerr holes" attract; modified Kepler law; inspiral | close in aim (several moving holes); different physics |
| Solnyshkov, Paquelier, Balmisse, Malpuech | 2026 | Analogue black hole merger in a polariton condensate | [2603.01664](https://arxiv.org/abs/2603.01664) | cites both | abstract | ≥4 vortices form common horizon | close in aim; different physics |
| El Fakhri, Di Labbio, Kadem, Ng, Ait Abderrahmane | 2017 | An analogy between the merger of two black holes and the collision of two point-vortices | [APS DFD](https://meetings-archive.aps.org/dfd/2017/kp1/114/) | web search | truncated abstract | vortex-collision analogy | background |
| Geelmuyden, Erne, Patrick, Barenghi | 2021 | Sound-ring radiation of expanding vortex clusters | [2105.11509](https://arxiv.org/abs/2105.11509) | cites Living Review | abstract | many vortices, effective flow field | background |
| Daniel, Bhore, Pachos, Liu | 2025 | Quantum teleportation between simulated binary black holes | [2503.10761](https://arxiv.org/abs/2503.10761) | cites Living Review | abstract | spin-chain "binary" | irrelevant |
| Trifa, Cafasso, Fattori, Pezzè | 2026 | Many-body gravitating quantum systems with BECs and dipolar analogue | [2602.23319](https://arxiv.org/abs/2602.23319) | cites both | abstract | gravitational entanglement, not flows | irrelevant |
| Barceló, Visser, Liberati | 2001 | Einstein gravity as an emergent phenomenon? | [gr-qc/0106002](https://arxiv.org/abs/gr-qc/0106002) | cites Visser 1998 | abstract | emergent-gravity programme | background |
| Girelli, Liberati, Sindoni | 2008 | Gravitational dynamics in Bose–Einstein condensates | [0807.4910](https://arxiv.org/abs/0807.4910) | Living Review ref [252] | abstract | BEC "gravity" = short-range modified Poisson | background |
| Sindoni | 2011 | Emergent gravitational dynamics from multi-BEC hydrodynamics? | [1011.4411](https://arxiv.org/abs/1011.4411) | cites Living Review | abstract | emergent Newtonian gravity in multi-BEC | background |
| Liberati, Girelli, Sindoni | 2009 | Analogue models for emergent gravity | [0909.3834](https://arxiv.org/abs/0909.3834) | cites Living Review | abstract | review of the above | background |
| Milgrom | 2006 | Massive particles in acoustic space-times: emergent inertia and passive gravity | [gr-qc/0601034](https://arxiv.org/abs/gr-qc/0601034) | cites both | abstract | particles in a potential flow obey WEP; passive only | background |
| Simula | 2020 | Gravitational vortex mass in a superfluid | [2001.03302](https://arxiv.org/abs/2001.03302) | cites Living Review | abstract | vortices as gravitating particles in "superfluid universe" | background |
| Mei | 2011 | Towards a possible fluid flow underlying the Kerr spacetime | [1104.3728](https://arxiv.org/abs/1104.3728) | cites Visser 1998 | abstract | builds a "flow" vector from Kerr's Riemann tensor | background |
| Jacobson | 2000 | Trans-Planckian redshifts and the substance of the space-time river | [hep-th/0001085](https://arxiv.org/abs/hep-th/0001085) | cites Visser 1998 | abstract | river/medium picture of horizon modes | background |
| Jacobson | 2003 | Introduction to quantum fields in curved spacetime and the Hawking effect | [gr-qc/0308048](https://arxiv.org/abs/gr-qc/0308048) | keyword | full text grep | no PG/flow-gradient derivation found | background |
| Cherubini, Bini, Filippi, Geralico | 2014 | Effective geometry of the n=1 uniformly rotating self-gravitating polytrope | [1408.4602](https://arxiv.org/abs/1408.4602) | cites Living Review | abstract | acoustic metric of a Newtonian self-gravitating fluid | background |
| Fabris, Piattella, Velten, Salako | 2013 | A note on acoustic black holes in neo-Newtonian theory | [1308.1859](https://arxiv.org/abs/1308.1859) | cites both | abstract | "Newtonian" here = hydrodynamics, not gravity | irrelevant |
| Baines, Berry, Simpson, Visser | 2020 | Painlevé–Gullstrand form of the Lense–Thirring spacetime | [2006.14258](https://arxiv.org/abs/2006.14258) | cites both | title (already on page) | | background (on page) |
| Visser, Liberati | 2022 | Painlevé–Gullstrand coordinates versus Kerr spacetime geometry | [2210.11057](https://arxiv.org/abs/2210.11057) | cites both | title (already on page) | | background (on page) |
| Novello, Visser, Volovik (eds.) | 2002 | Artificial Black Holes (book) | [library record](https://libcat.library.tamu.edu/Record/in00002248652/Description) | web search | not read (catalogue only) | chapters by Visser, Unruh, Volovik, Garay, Leonhardt | background |

## 3. What was searched

- INSPIRE `refersto:recid:451722` (Visser 1998): 746 citing records; `refersto:recid:682567` (Living Review):
  1554; merged 1897 unique. All titles filtered by regex for binary / several / multiple / two / merger / collision
  / N-body / Newtonian / emergent gravity / Painlevé / river / vortex / bathtub / Kerr / surface gravity /
  temperature / tunnelling; about 300 titles scanned by eye, about 30 abstracts read.
- INSPIRE `refersto:recid:502944` (Parikh–Wilczek): 1982 citing records, titles filtered the same way. Nothing on
  several bodies or on flow gradients beyond acoustic-hole papers.
- INSPIRE abstract searches: "double sink"; "acoustic black holes" + binary; "analogue/analog black hole merger";
  "multiple vortices" + "black hole"; "surface gravity" + Painlevé + gradient (0 hits); "peeling" + "surface gravity"
  (7); "acoustic" + "Newtonian gravity" + analog (0); "vortex pair" + "black hole" (0); "two black holes" +
  "analogue gravity" (0).
- Web search: analogue binary / two vortices; river model + Hawking temperature from flow gradient (no source
  states it in river-model words, but Visser 2001 does in PG form); Novello–Visser–Volovik book contents.
- Full texts read (arXiv PDFs, extracted locally): Living Review v3, Visser 1998, Visser 2001, Parikh–Wilczek,
  Barceló et al. 1011.5593, Hamilton–Lisle, Jacobson gr-qc/0308048 (grep), Assumpcao et al., Solnyshkov et al. 2023
  (grep).
- Could not access: the arXiv query API returned empty responses throughout (INSPIRE used instead); Springer page of
  the Living Review (login redirect; arXiv v3 used); Unruh 1981 PRL (paywalled, not opened); Novello et al. book;
  the APS 2017 abstract beyond its first sentence. Semantic Scholar not used, since INSPIRE's citing lists were
  complete for these papers.
