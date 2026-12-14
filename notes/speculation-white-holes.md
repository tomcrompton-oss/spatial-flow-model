# White holes: the four hunches in the Model to-do's Speculation section

Written 2026-12-11. These are working notes, not a page. The scratch scripts are in `notes/speculation-white-holes/`.
They print to the terminal and write no run folders, so the backgrounds-file rule for studies does not apply to them.
If any of this becomes a page, the runs behind it should be redone as proper studies.

| Hunch | Verdict |
| --- | --- |
| 1. Does a white hole's horizon have a temperature? | **Holds up. Worth a rabbit-hole page.** The flow picture gives the right answer and shows why. |
| 2. A white hole and a black hole near each other | **Mostly covered already.** Drop it as a page. One paragraph could go into the existing page. |
| 3. A rotating white hole | **Holds up, but it is small.** It works best folded into the page for hunch 1, along with the inner-horizon result below. |
| 4. White holes as antimatter | **Drop it.** Nothing in the flow picture connects the two. |

---

## 1. A white hole's horizon and Part 6's temperature

### What was tried

Part 6 sets a horizon's temperature from how fast the flow speeds up across it, $|du/dr| = c/(2r_s)$. The magnitude
is the same for the outflow $u = +c\sqrt{r_s/r}$, so the *number* Part 6's formula gives is Hawking's temperature
again. The question is whether the reason behind the number still holds. On Part 6's page that reason is light
peeling off the horizon.

`white_horizon.py` mirrors `studies/horizon_peeling.py` with the engine's own white body (`SpecialFlowCalculator`,
`Body(black=False)`, second order). It sends light straight *in*, from outside the horizon and from inside it.

### What came out

- **The light does not peel away from the horizon. It piles up on it.** Light sent in moves at $u - c$, which near
  the horizon is $-|du/dr|\,(r - r_s)$. So its distance from the horizon *shrinks* exponentially, at the same rate:
  - from $3\,r_s$ and from $1.5\,r_s$, $\ln|r-r_s|$ changes at $-0.49999\,c/r_s$ against the expected $-0.5$ (the
    same at half the step);
  - the timings match exact general relativity to $1.7\times10^{-7}\,r_s/c$, in the white hole's time (the time
    reverse of a black hole's outgoing light);
  - from *inside*, at $0.5\,r_s$, light sent in is carried out by the faster-than-light outflow and closes on the
    horizon from below at $-0.50001\,c/r_s$.

  So the white hole's horizon gathers light from both sides, where a black hole's horizon spreads light out from it.
- **The light is blueshifted without limit.** Two rays sent in $0.01\,r_s/c$ apart end up closer together in the
  flowing space by a factor of $e$ every $2\,r_s/c$. They are $3.8\times10^{-3}\,r_s$ apart at $t = 1$ and
  $1.3\times10^{-8}\,r_s$ apart at $t = 30$, a factor of $3\times10^{5}$, with the ratio between successive readings
  tending to $e^{0.5\Delta t}$. That gap is the wavelength measured by observers carried out with the space. This is
  the mirror image of the black hole's exponential redshift.
- **Part 6's second route, the clock held still, is unchanged.** The acceleration of space $g = u\,du/dr$ is
  quadratic in $u$, so it is the same for both holes. A clock held just outside a white hole needs the same push and
  sees the same Unruh glow. This is the case of a hole sitting in a warm bath at Hawking's temperature, and there
  black and white holes cannot be told apart. That is Hawking's own argument (Hawking 1976, *Black holes and
  thermodynamics*, Phys. Rev. D 13, 191).
- **Part 6's pair argument has nowhere to put the partner.** A negative-energy partner can exist only where space
  flows faster than light. In a black hole that region holds on to it. In a white hole it is the region that
  everything leaves. Its partner modes are swept out *onto* the horizon and pile up there with the rest.

### What the known physics says, and where the flow picture agrees

- **It agrees on the classical instability.** Matter or light falling towards a white hole piles up and blueshifts
  at the past horizon, and the white hole turns into a black hole: Eardley, *Death of white holes in the early
  universe*, Phys. Rev. Lett. 33, 442 (1974). The pile-up above is the flow picture of this.

  One caveat must be kept. Barrabès, Brady and Poisson (Phys. Rev. D 47, 2383, 1993) argue that the death is
  caused by the gravity of the accreted matter, not by the blueshift as such. The flow picture shows only the
  piling-up, and the gravity of what piles up is outside a test-particle simulation.
- **It agrees on the quantum instability.** In a white hole the quantum field's energy near the past horizon
  diverges (Zel'dovich, Novikov and Starobinsky, *Quantum effects in white holes*, JETP 39, 933, 1974). With a
  white hole whose horizon has an end, the flux to infinity is infinite (Wald and Ramaswamy, *Particle production by
  white holes*, Phys. Rev. D 21, 2736, 1980). Those authors read it as a hint that quantum gravity is not
  time-symmetric. So the answer to "what would its radiation be?" is not a gentle thermal glow but a divergence, the
  quantum form of the blueshift above. It is not "nothing" either.
- **It agrees with the laboratory.** In water-tank analogues the *white*-hole horizon, where counter-flowing water
  blocks surface waves, is where most "Hawking" measurements have been made. Incoming waves are converted into
  pairs of opposite-energy waves at a rate set by the flow's gradient at the blocking point (Weinfurtner and others,
  Phys. Rev. Lett. 106, 021302, 2011; Euvé and others, *Observation of noise correlated by the Hawking effect in a
  water tank*, Phys. Rev. Lett. 117, 121301, 2016). The process is *stimulated* by what comes in, and those authors
  stress that it is classical. Water waves can do this without blowing up because their speed depends on their
  wavelength, and that stops the blueshift. Light in general relativity has no such cut-off. That is exactly the
  difference between the tank, where it is tame, and the white hole, where it diverges.

### Verdict

**Holds up. Worth a rabbit-hole page** ("A white hole's horizon", for example), placed after Part 6.

- Its centre is the mirror of the peeling player: light sent in, piling up from both sides.
- Its message: the same steepness of flow gives the same number, but the white horizon squeezes where the black one
  stretches. So instead of a steady glow it has a runaway, classically (Eardley) and quantum mechanically
  (Zel'dovich, Novikov and Starobinsky; Wald and Ramaswamy).
- The held-clock route gives a temperature that agrees, for a hole in equilibrium (Hawking 1976).
- Before it goes on a page, `white_horizon.py` should be made a proper study with a run folder and a backgrounds
  file.

---

## 2. A white hole and a black hole near each other

### How much is already covered

[A White Body Beside a Black Body](../docs/seams/white-and-black.md) covers most of this hunch for bodies at rest:

- the flow through the seam, and the jump along it;
- the clocks' disagreement that no seam can remove, and the swirl round the seam;
- paths and times of light and particles against first-order post-Newtonian general relativity;
- the corrected crossing rule.

What it leaves out is the case where the horizons matter, and bodies that move.

### What was considered, and why no run was made

- **Nothing to compare with.** There is no exact solution of general relativity for two holes held apart at rest.
  Even two black holes need a strut between them (the Bach–Weyl solution, 1922), and a white hole attracts like a
  black one. A pair close enough for its horizons to matter would therefore fall together. The page already says
  that a white body and a black body in motion should not be expected to work with this seam. A run near the
  horizons would have nothing to be checked against, so none was made.
- **The joined horizon.** In the model's default combination ($|u|^2 = \sum 2GM/d$), the flow's *speed* does not
  depend on which way each body's flow points. So the surface where the flow reaches $c$ is the same for all three
  pairs, and for equal masses the two horizons join when the holes are closer than $4\,r_s$ (on the midline,
  $8GM/D = c^2$).

  For the mixed pair, the seam would cut that joined surface into a white half and a black half. At the waist the
  flow runs along the seam, outward at $c$ on one side and inward at $c$ on the other. General relativity has no
  such object, because a future horizon and a past horizon are different kinds of surface and cannot be one smooth
  surface. This is an artefact of the model's regions, not a prediction.

  The clocks' disagreement on the seam grows as $\sqrt{r_s D}$. At touching distance it would be several $r_s/c$.
- **Paths between the holes.** In the flow picture, space leaving the white hole crosses the seam and falls into
  the black hole, so whatever the white hole throws out can be swallowed. That is a correct statement about the
  model's flow, but it adds nothing beyond the existing page's player.
- **The useful link is to the laboratory.** A *flow* that speeds up through the wave speed and then slows back
  through it has a black-hole horizon followed by a white-hole horizon. With waves whose speed depends on their
  wavelength, waves trapped between the two horizons bounce back and forth, and the Hawking process amplifies
  itself: the "black hole laser" (Corley and Jacobson, Phys. Rev. D 59, 124011, 1999). Steinhauer reported it in a
  Bose–Einstein condensate (Nature Physics 10, 864, 2014). This is a single flow line through two horizons, not two
  holes side by side, and light in general relativity has no dispersion, so it has no counterpart for light.

### Verdict

**Drop it as a page.** The existing page covers what the model can test. If anything is added, it should be one
paragraph on that page or in the hunch-1 page: the black-and-white horizon pair of the analogue experiments (the
"black hole laser"), as the place where white and black horizons really do meet.

---

## 3. A rotating white hole

### What was tried

Run backwards in time, the river metric $ds^2 = -c^2dt^2 + |d\mathbf{x} - \mathbf{u}(dt + \boldsymbol\alpha\cdot
d\mathbf{x}/c)|^2$ becomes the same form with $\mathbf{u}\to-\mathbf{u}$ and $\boldsymbol\alpha\to-\boldsymbol\alpha$.
That is a white hole spinning the *other* way, because Kerr is unchanged by $(t,\varphi)\to(-t,-\varphi)$.

To keep the same spin, mirror $\varphi$ as well. That restores $\boldsymbol\alpha$. A rotation matrix is unchanged by
$t\to-t$ and reversed by the mirror, so the prediction is: **the river flows out, $\boldsymbol\alpha$ is kept, and
the twist turns the other way.**

`rotating_white.py` tests this by brute force. It reverses `KerrFlowCalculator`'s flow and tries every combination
of signs for $\boldsymbol\alpha$ and the twist. For each, it compares light bending past a hole of spin 0.9 with
exact Kerr. The bend from infinity to infinity does not depend on the time coordinate, and the outside is Kerr's for
either hole.

### What came out

| White river, spin 0.9 | Bend against exact Kerr − 1, $b_0 = \pm30$ and $\pm12\,M$ |
| --- | --- |
| $\boldsymbol\alpha$ kept, twist reversed (the prediction) | $+0.8$ to $+9\times10^{-6}$; it halves with the step, as the engine's error does (black river: $-1.3$ to $-2.1\times10^{-5}$) |
| $\boldsymbol\alpha$ kept, twist kept | $\pm6\%$ to $\pm30\%$ |
| $\boldsymbol\alpha$ reversed, twist kept | $\pm7\%$ to $\pm28\%$; but against exact Kerr of the *opposite* spin, $9\times10^{-6}$: it is the plain time reverse, a white hole spinning the other way (checked later, in studies/white_horizon.py) |
| $\boldsymbol\alpha$ reversed, twist reversed | up to $1.2\%$ |
| $\boldsymbol\alpha$ kept, no twist | $\pm3\%$ to $\pm13\%$ |

- **The prediction is the only combination that works.** A rotating white hole in the river model is the Kerr river
  flowing out, with its twist reversed. The frame dragging seen from outside is unchanged, because it is a property
  of the outside geometry. That is why the orbit and light tables of Rotating Black Holes would come out the same.
- **The horizon is not where the river reaches $c$.** Light sent straight in towards the white hole hovers at
  $r = 1.435891\,M$ after 100, 200 and 400 $M/c$. That is Kerr's outer horizon $r_+ = 1.4359\,M$, not $2M$, where
  the equatorial river reaches $c$ (the ergosurface). The ergosphere is the same region as the black hole's: the
  river's speed there is the same, only its direction is reversed.
- **A by-product: the inner horizon of a *black* spinning hole behaves like a white hole's horizon.** This is in
  `inner_horizon.py`. Light of the outgoing principal family (impact parameter $b = a$), sent out from between the
  horizons or from inside the inner one, collects at $r_- = 0.564108\,M$ (exact $0.564110$) from both sides.

  Its distance from $r_-$ shrinks at $0.385$–$0.388\,c/M$, steady to $10^{-3}$ over three halvings of the step,
  against the inner horizon's surface gravity $\kappa_- = 0.3864\,c/M$. The fit window runs out to $10^{-2}\,M$,
  where the approach is not quite exponential, so this is good to about half a per cent.

  This is the same pile-up as at the white hole in hunch 1. It is the classical blueshift instability of the inner
  horizon (Penrose 1968; Simpson and Penrose 1973), which grows into mass inflation (Poisson and Israel, Phys. Rev. D
  41, 1796, 1990).

  The river does *not* slow back below $c$ there: the equatorial river's speed rises all the way in. The gathering
  comes from the twist and $\boldsymbol\alpha$, not from the speed. So "a white horizon is where the flow slows
  through $c$" is true for non-spinning holes and for analogue fluids, but not for the inner horizon of Kerr.

### Verdict

**Holds up, but there is little to see.** The rotating white hole's outside, ergosphere, frame dragging and paths
are the black hole's. The only new facts are that the twist reverses and that the horizon is the past one.

It does not need a page of its own. Two short sections in the hunch-1 page would carry it:

- "a spinning white hole": the reversed twist, with the table above;
- "a white horizon inside every spinning black hole": the inner-horizon pile-up, which links Part 1's rotating page
  to known physics (mass inflation).

The second is the more interesting of the two.

- The bend check is for the equatorial plane only, which is all `engine/kerr.py` has. Orbits past the white river
  were not run.
- The test particles do not carry the river's own gravity, so mass inflation itself is out of reach. Only the
  blueshift that drives it can be shown.

---

## 4. White holes as antimatter

### What was considered

The flow picture separates the properties that change under time reversal from those that do not:

- **The flow's direction changes.** It is a velocity, so $t\to-t$ reverses it. A white body is a *source* of space
  ($\nabla\cdot\mathbf{u} > 0$) and a black body a *sink*.
- **The mass does not change.** The pull is $\mathbf{g} = (\mathbf{u}\cdot\nabla)\mathbf{u}$, quadratic in
  $\mathbf{u}$, so it is the same for both. Mass is set by $\mathbf{g}$, not by which way the flow points. A white
  hole has positive mass and attracts. This is on the existing White Holes page.
- **Outside a body at rest, the direction is not observable.** The Seams page's three pairs give general
  relativity's paths and times whichever way each body's flow points. So for ordinary bodies "black" and "white"
  are a choice of description. A star made of antimatter could be drawn either way, as a star of matter could. Only
  horizons make the direction physical.
- **Antimatter falls down.** ALPHA-g measured antihydrogen's acceleration as $0.75 \pm 0.13 \pm 0.16\,g$, ruling out
  repulsion (Anderson and others, Nature 621, 716, 2023). So antimatter's own flow, if it has one, pulls in like
  matter's.
- **The Feynman–Stückelberg picture does not carry over.** That picture treats a positron as an electron moving
  backwards in time. It concerns the *paths* of particles in a fixed spacetime, and it needs charge conjugation as
  well. A white hole is a reversal of the *spacetime*. Time reversal alone does not turn matter into antimatter. CPT
  does, and in CPT the flip of the flow comes from the T.
- **The one true statement is empty.** CPT maps a black hole made of matter onto a white hole made of antimatter.
  But a black hole keeps no record of what it was made of, so "made of antimatter" carries no meaning there.
- **The speculative literature that ties antimatter to time reversal through gravity predicts antigravity.**
  Examples are Villata, *CPT symmetry and antimatter gravity in general relativity*, EPL 94, 20001 (2011), and the
  Dirac–Milne universe of Benoit-Lévy and Chardin, A&A 537, A78 (2012; this reference has not been checked against
  the journal). ALPHA-g's result is against those proposals. Villata himself now says it seriously undermines his
  framework (arXiv:2503.03846, 2025). The flow model, where both kinds attract, would not support them anyway.

### Verdict

**Drop it.** Beyond the shared phrase "backwards in time", nothing connects the two. In the flow picture the
reversed quantity, the flow's direction, is not the one that carries the mass. Outside a horizon it is not even
observable. The one exact statement (CPT) is empty because of the no-hair property. The papers that pursue the link
predict antigravity, which the measurement goes against.

---

## For the to-do doc

The Speculation section's four items could become:

- **Item 1:** promote it to a planned rabbit-hole page, "A white hole's horizon", with items 3 and 2's useful parts
  folded in.
- **Item 2:** mark it covered by `seams/white-and-black.md`, apart from the black-hole-laser paragraph.
- **Item 3:** fold it into item 1.
- **Item 4:** drop it, with the reasons above.
