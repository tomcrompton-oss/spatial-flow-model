# Two flows at once, for moving bodies: a design note

December 2026. A working note, not a website page. Two Flows at Once (`docs/rabbit-holes/superposition.md` and the
pages under it) keeps each body's flow everywhere, as a stream with a density, and writes each stream as a wave.
Waves or Seams? found that it agrees with the seam picture on everything that can be measured. It also found three
limits: it is built only for bodies at rest, it adds a free constant, and it still needs a rule for which stream
carries a moving thing, which is "the seam under another name". The Waves and Harmonic Time
(`docs/rabbit-holes/waves-harmonic-time.md`, on the branch `pn-term-split`, PR #67, not yet merged) then found that
both waves are counted on one clock, general relativity's harmonic time.

This note asks how the wave picture could be taken to bodies that move, and what would make it more than a second
account of the seam picture. It covers five things:

- how each stream would be built for a moving body, and how the two are added;
- a rule for what carries a moving thing, built from the waves alone, and how to test it;
- which of the moving-body corrections that models 2.3 and 3.3 copy from general relativity's metric the streams
  could supply;
- a first study, `studies/streams_pair.py`, which has been run. Its results are below;
- stage 3, the rule tried in the seam picture, which has been built and run. Its results are below too.

A second session is building the same corrections inside the seam picture, from the model's four sources. Its note
is `notes/corrections-from-parts.md`, in that session's worktree and not yet committed. The section "Where the two
routes should agree" lists the numbers on which the two can be compared.

## In short

- **The streams cannot supply the corrections by themselves.** A stream is a family of falling clocks in a spacetime
  that is already there. The corrections of models 2.3 and 3.3 are properties of that spacetime, written in a
  stream's time. Some law for the spacetime has to be added, in either picture.
- **The law the wave picture needs is short, and it can be said in the waves' own terms.** It has three rules:
  - each body's field is its field at rest, boosted to its velocity;
  - the bodies' slowings of a clock multiply;
  - each body takes in space at a rate fixed by its own clock.

  With these three rules, and none of the terms that models 2.3 and 3.3 copy from general relativity's metric, the
  pair moves exactly as Einstein, Infeld and Hoffmann's equations (EIH) say. The first study shows this, exactly. But
  the second and third rules are the ball law, Einstein's equation for observers at rest, read in the waves' terms.
  They restate that law. They do not derive it.
- **The real gain is a rule for carrying things.** Both waves are drawn on one clock, so a moving thing can change
  from one stream to the other anywhere. It keeps that clock, and its momentum changes by the gradient of the two
  waves' phase difference. No stream has to be chosen, and no seam is needed. If the rule holds, several of the seam
  picture's open problems should go with it:
  - the times having to agree on a moving seam;
  - the carried flow's 200,000 µas;
  - one potential existing only for circles.

  The rule carries straight back to the seam picture, and stage 3 has tested it there. Light past Jupiter that
  crosses the carried flow's seam was 200,000 µas off general relativity, and with the rule it is under a
  microarcsecond. A white body beside a black one, moving, now comes as near general relativity as two black bodies
  do.
- **Nothing here can give a prediction that differs from general relativity.**

## Where the wave picture stands

For bodies at rest, the wave picture has four things.

- **Each body's stream over the whole plane.** Each is written as a wave, $\psi_k = \sqrt{\rho_k}\,e^{-iS_k/\kappa}$.
  Its phase $S_k$ is the stream's own $S$, with $\mathbf u_k = -\nabla S_k$. Its density $\rho_k$ keeps the amount of
  space: $\nabla\cdot(\rho_k\mathbf u_k) = 0$ away from the body.
- **The intake rule.** Each body takes in space in proportion to its mass, so the two streams are equal where the
  pulls cancel.
- **The waves added.** Their fringes are the possible seams. On each stream's tail, where its rays are focused behind
  the other body, a Bessel wave stays finite.
- **One clock.** Both waves are counted on harmonic time, which is the average of the inflow's time and the
  outflow's.

One result already rules out the most natural carrier. The two streams' currents added together point along Newton's
pull to within a degree or two, but they are 1% to 7% smaller and have a little swirl (Waves and Streams). A flow
with swirl is not a free-fall flow, so a thing carried by the combined current would not fall as Newton says. The
carrier has to be one of the streams, or a rule that makes the choice of stream not matter.

## What would make it more than a second account

Any one of three things would. The seam picture has none of them now.

1. **A carrier rule built from the waves alone.** It would choose no stream, and it would match general relativity's
   paths everywhere, including behind a body, where the other body's stream folds.
2. **The moving-body corrections from the streams.** Then models 2.3 and 3.3 would copy less from general relativity's
   metric. The test is whether the pair's motion matches EIH's with those corrections left out.
3. **Something the seam picture cannot do.** Two examples are bodies off circles without one potential, and moving
   seams where the times do not agree.

This note's answer is that the first is likely, and that it brings the third with it. The second holds only in a weak
form.

## Step 1: a stream for a body that moves

There are two ways to build it.

- **A. The body's flow, boosted.** Take the stream of the body at rest and Lorentz-boost it to the body's velocity. Near
  the body this is right. Far away, though, each stream's space moves with its own body. The two streams then share no
  rest frame, and their waves have different frequencies, so they cannot be added into a steady pattern. Each boosted
  stream also solves its own body's equation, not the pair's, so their sum solves neither.
- **B. Clocks falling from rest far away, through the pair's whole field, onto one body.** Stream $k$ is the family of
  clocks that start at rest far away, in the frame of the pair's centre of mass, and end on body $k$. Its phase
  $S_k(\mathbf x, t)$ solves Hamilton and Jacobi's equation with the pair's whole potential,
  $$\partial_tS_k = \tfrac12|\nabla S_k|^2 - \Phi,$$
  which is the same equation for both streams. They differ only in where their clocks end. Near body $k$, the stream
  is body $k$'s own flow carried at the body's velocity, which is option A, because a body moves with its own space
  (Part 4). Its wave obeys
  $$i\kappa\,\partial_t\psi_k = -\frac{\kappa^2}{2}\nabla^2\psi_k - \Phi\,\psi_k,$$
  which is the waves pages' equation with its rate in time, to the same order in $\kappa$. Both streams obey the same
  linear equation, so their sum is a solution too. That is the reason the waves add, and it holds only for option B.

**Option B is the one to build.**

- Its time is $T_k = t + W_k/c^2$, with $t$ harmonic and $W_k = S_k + \chi_k/c^2$ once the stream has its correction.
- Its density follows from continuity, $\partial_t\rho_k + \nabla\cdot(\rho_k\mathbf u_k) = 0$. Along each ray it also
  follows from the harmonic-time page's $d\ln\rho/d\tau = \Box T$.
- Its strength is the body's intake. That is in proportion to the body's mass, fixed by the body's own clock, and
  counted in the frame where the body is at rest. This is rule T of the first study, below.
- **On circles** it is steady in the frame that turns with the pair. It is then the turning flow with Jacobi's
  constant 0 that model 3.3 uses, with both branches kept. Model 3.3 keeps one branch at each place, joined where the
  two are equal. `engine/carried.py`'s turning flow already gives each branch's $S$, through the ray field's
  `action(y, k)`. That returns nothing where a branch's rays do not reach, which marks where the branch cannot be
  used.
- **Off circles** it changes with time. It is then the flow that the seam picture lacks off circles, where one
  potential does not exist.

**How the two streams are added.** There are two kinds of adding, and they should be kept apart.

- **The waves add as waves.** $\Psi = \psi_1 + \psi_2$, on the common clock, with strengths set by the intake rule.
  The fringes move with the bodies. On circles they stand still in the turning frame. The sum's current carries
  nothing, as the section above showed.
- **The bodies' fields join by a field law.** The field is the spacetime both streams fall through. Each body's field
  is its own field, boosted. The fields join by rule L of the first study: the logarithms of a still clock's rates
  add, and the shifts and the spaces add.

## Step 2: what carries a moving thing

**The rule.** A thing carries its own momentum on the common clock. That means its place, its harmonic time $t$, and
its momentum as a covector, $(p_t, p_i)$. To step it, any stream may be used whose wave is in its ray limit where the
thing is. To change from stream $j$ to stream $k$, at any place, the event and the covector are kept, and only their
description changes. In the streams' own times, $T_k = t + W_k/c^2$, the change reads

$$T_k = T_j + \frac{W_k - W_j}{c^2},\qquad
P^{(k)}_T\Big(1 + \frac{\partial_tW_k}{c^2}\Big) = P^{(j)}_T\Big(1 + \frac{\partial_tW_j}{c^2}\Big),\qquad
P^{(k)}_i + \frac{P^{(k)}_T\,\partial_iW_k}{c^2} = P^{(j)}_i + \frac{P^{(j)}_T\,\partial_iW_j}{c^2},$$

where $\partial_t$ is taken at a fixed place in harmonic coordinates. In words:

- the energy in the stream's time changes only if the jump in time, $W_k - W_j$, changes with time, which it does when
  the bodies move;
- the momentum changes by the energy times the gradient of that jump, in whatever direction the gradient points.

**The crossing rule is a special case.** Take bodies at rest, at a seam where $W_k - W_j$ is the same all along it. The
gradient is then across the seam, and the rule becomes the seam picture's crossing rule: the energy is kept, and so
is the momentum along the seam. Away from such seams the rule still holds, but it changes the momentum along the
surface too.

**In the waves' terms.** A thing's momentum relative to a stream is its phase gradient relative to that stream's wave.
Changing stream refers it to the other wave's phase instead. So the rule uses the two waves' phases and their common
clock, and nothing else. No stream is chosen, because on the common clock every usable stream gives the same motion.

**Why the streams agree.** At Newton's order, a clock moving at $\mathbf v$ has the same rate on the common clock in
every stream:

$$\frac{d\tau}{dt} = 1 + \frac{\partial_tS_k - \mathbf v\cdot\mathbf u_k - \tfrac12|\mathbf v - \mathbf u_k|^2}{c^2}
= 1 - \frac{\Phi + \tfrac12v^2}{c^2}.$$

It is the same because each $S_k$ solves the same Hamilton and Jacobi equation. At the next order it holds once each
stream has its correction $\chi_k$, that is, once each stream is general relativity's spacetime written exactly in its
own time. **So the carrier question and the corrections question are one question.** A stream can carry things
exactly wherever it is exact.

**Where a stream may be used.** It may be used where its wave is in its ray limit, that is, where the waves pages'
measure $q$ is small. Behind body $j$, stream $k$'s clocks are focused. The light body's stream is seven times denser
behind the heavy body than on its own side, and on the axis it becomes the Bessel tail wave. There stream $k$'s flow
is not a free-fall flow, and stream $j$ is used instead. Near and behind each body its own stream can be used, so
every place should have at least one. Stage 1 checks that the two streams' fold regions do not overlap.

**The tests**, each against general relativity's paths, are stages 1 to 3 below:

- (i) bodies at rest, with switches made anywhere, and a ray down a stream's tail;
- (ii) bodies on circles, with each branch of the turning flow as a stream;
- (iii) the common clock carried across the carried flow's seam, off circles.

The seams interlude already did a version of (iii) at rest, for a white body beside a black one, where the times
cannot agree. The light's times were off by 8.25 ms until the static time was carried across the seam.

## Step 3: the corrections

**Why the streams alone cannot supply them.** A stream is a solution of Hamilton and Jacobi's equation in a given
spacetime. Its clocks fall; they do not make the field they fall through. The corrections of models 2.3 and 3.3 are
these:

- the flow slowed, $u^2 = 2\Phi(1 - \Phi/c^2)$;
- the correction $\chi$;
- the moving potentials, $4GMV/(rc^2)$.

Each is a property of the spacetime written in a stream's time. Change the spacetime, and the same streams exist with
different corrections. So the question is not whether the streams make the corrections. It is which law for the
spacetime the wave picture needs, and whether that law can be said in the waves' own terms. The seam picture needs the
same law. The other session's note says so too: the ball law is Einstein's equation, put in from outside.

**The pieces, and which route supplies each.** "Seam route" means the other session's four sources: the flow, special
relativity, the clocks and rulers of another body's field, and the ball law.

| Piece of general relativity's first-order metric | Seam route | Wave route |
| --- | --- | --- |
| Each body's own field, $U_b$ and $-2U_b^2$ | the flow | the flow: each stream's own body |
| The moving potentials $-4U_i$, the kinetic $\tfrac32v^2$, and the part of $\tfrac12\partial_t^2\sum mr$ that depends on velocities | special relativity: the field at rest, boosted | the same boost: each stream built at rest, then boosted |
| The field following its body's acceleration, through $4U_j$'s rate | the field carried with its body | the same |
| The binding, $-U_{\rm others}$ at each body | the other bodies' rulers (the equivalence principle), with the ball law's share | each body's intake fixed by its own clock and counted in its rest frame, which is Tolman's redshifted mass; the equivalence principle is then a check |
| The products of different bodies' potentials in $-2U^2$ | the ball law: clock rates multiply | the same rule (L); the waves give no reason for it |
| $2U$ in space with more than one body | the ball law: spaces add | the same |
| The part of $\tfrac12\partial_t^2\sum mr$ that depends on accelerations | the ball law: the field's delay at the speed of light | cannot: the streams as built have no delay. It matters only from three bodies on, because for two it is exactly zero |
| $\chi$, including its part across the flow | solved from the built metric | solved from the same metric, stream by stream |
| The second order | neither | neither |

The two routes split the binding's share of the equivalence principle in different words, but the factor is the same.
Near body 2, its field set in body 1's clocks and rulers gives $-6$ for the term in $m_2a/r_2$ (check B), with
$a = U_1$ at body 2. The seam route reads $-2$ of this as body 2's distances stretched by body 1's rulers. The wave
route reads it as body 2's intake fixed by its own clock. Both give body 2's mass a factor $1 - a$. They agree because,
in general relativity's field at this order, a clock and a ruler are changed by the same factor.

**What the wave route could supply, and what it cannot.**

- **It can supply,** as the seam route does, each body's own field (the flow), the moving potentials and the kinetic
  part (the boost), and the field following its body.
- **It can supply in its own words, with one postulate added,** the binding, as each body's intake fixed by its own
  clock. The postulate is that the strength of a body's field is its intake of space, counted on the common clock of
  the frame where the body is at rest. That is the ball law's source, Tolman's redshifted mass. The waves make this
  reading natural, but they do not force it. The first study shows that the equivalence principle is what picks this
  clock out of the three tried.
- **It cannot supply** three things:
  - the ball law in empty space, which gives the products of different bodies' potentials and the space between them;
  - the field's delay at the speed of light, from three bodies on;
  - anything at the second order.

  Check D's finding stands: the binding needs Einstein's equation, through its source. The wave route can only give
  that source a reading.

## The first study: `studies/streams_pair.py`

**What it builds.** It builds the pair's field to the first order beyond Newton, in harmonic coordinates, in the wave
picture's way, with none of model 2.3 and 3.3's terms typed in from general relativity's metric. That means no
$-2U^2$, no formula for $\psi$, and no $-4\mathbf U_j$. It has three parts.

- **Each body's own field** is the one-body flow of Part 1, $g_{00} = -1 + 2m/R - 2m^2/R^2$ and
  $g_{ij} = (1 + 2m/R)\delta_{ij}$. It is Lorentz-boosted to the body's present velocity. The boost is checked
  exactly at the start of each run, by `studies/field_from_bodies.py`'s part A.
- **The fields join** by one of two rules:
  - **K**, the squares of the bodies' own flow speeds add, as at Newton's order;
  - **L**, the bodies' slowings of a clock multiply.
- **Each body's mass in its field** is set by one of three rules for its intake:
  - **0**, its rest mass;
  - **T**, its intake fixed by its own clock and counted in the frame where it is at rest, $m(1 - U_{\rm others})$;
  - **Lab**, the same counted on the clock of the frame where it moves, $m(1 - U_{\rm others} - v^2/2)$.

**Four judges,** none of which the rules were fitted to:

- **EP,** the equivalence principle. Near body 2, the term in $m_2a/r_2$ must be $-6$ (part B).
- **Ball,** the ball law. For observers at rest between two bodies at rest, in empty space, $\Delta_\gamma N = 0$ to
  $\epsilon^4$, at three points.
- **Pair.** Body 1's acceleration is the regularized geodesic: Hadamard's finite part, as in check D. Two pairs are
  used, at general places and velocities in three dimensions, with mass ratios 3/2 and 1/3. The result is compared
  with EIH, along the line between the bodies (in units of $m_1m_2/r^3$) and across it.
- **Circle.** The same for each body of a pair on Newton's circle. It gives $A$ in
  $\omega^2 = (GM/a^3)(1 + A\,GM/ac^2)$, the number Part 4 compares. It is run for equal masses and for one three
  times the other.

**The run.** It is `logs/streamsPair/streamsPair_2026-12-14_11-31-22/`. It uses sympy, so every figure is exact and
there is no step to halve. It takes about 70 seconds, in one process. It draws nothing, so it has no backgrounds.

| Rule | EP: term in $m_2a/r_2$ (−6 wanted) | Ball law | Pair less EIH, along the line | Pair, across | Circle: $A$ | Judges passed |
| --- | --- | --- | --- | --- | --- | --- |
| K, 0: squares add, rest mass | 0 | fails (0.19) | −1 | 0 | $-3 + 3\nu$ | none |
| K, T: squares add, intake on its own clock | −2 | fails (0.19) | 0 | 0 | $-3 + \nu$ | pair, circle |
| L, 0: slowings multiply, rest mass | −4 | passes | −1 | 0 | $-3 + 3\nu$ | ball |
| **L, T: slowings multiply, intake on its own clock** | **−6** | **passes** | **0** | **0** | $\mathbf{-3 + \nu}$ | **all four** |
| L, Lab: slowings multiply, intake on the lab clock | −6 | passes | $+rv_2^2/2m_1$ | 0 | $-3 + \nu/2$ | EP, ball |
| *EIH, general relativity's* | *−6* | | | | $-3 + \nu$ | |

The EP's term comes out as $-2\beta - 4c$, with $c = 1$ for L and $\beta = 1$ for T and Lab. Along the line, the
products add exactly 0, the binding adds exactly 1, and Lab's extra slowing adds $rv_2^2/2m_1$, which is 0.18 and 0.30
for the two pairs. Across the line every rule matches EIH. So the boost alone gives all of EIH's terms that depend on
the velocities.

**What each outcome means for the main line.**

- **L, T alone passes all four.** The corrections that models 2.3 and 3.3 copy can be replaced by a build from three
  rules: the boost, slowings that multiply, and the intake fixed by the body's own clock. Nothing else from general
  relativity's metric is needed for two bodies. Each rule has a reading in each picture. This is what the other
  session's study is building in the seam picture. It does not remove Einstein's equation, because L and T are the
  ball law's empty-space part and its source at this order.
- **K, T passes the pair and the circle, but fails the EP and the ball law.** The products of the two bodies'
  potentials average to zero over a small sphere round each body, so a pair's own motion cannot tell whether
  slowings add or multiply. Matching EIH, or Part 4's $A$, is therefore not enough to fix the field law. The products
  do act on a third body near the pair, a test mass or a moon, and on clocks between the bodies. Those are the tests
  that can see them.
- **L, 0 (no binding) gives $A = -3 + 3\nu$,** Part 4's row for "the other body's field alone". So that row is
  exactly the binding left out. A body's intake has to be counted on its own clock, not on the clock far away.
- **L, Lab gives $A = -3 + \nu/2$.** Counting the intake on the clock of the frame where the body moves counts the
  body's slowing by its speed twice: once there, and once more in the boost.
- **The delay's part that depends on accelerations is exactly zero for two bodies.** The study leaves it out and
  still matches EIH along and across the line. This agrees with check D's 0 along the line. The reason is that each
  body's acceleration points along the line between them.
- **Had L, T failed,** the boost-and-Tolman account would be wrong, and the wave route would have nothing to offer
  the corrections. It did not fail.

## Stage 3: the crossing by one clock

Stage 3 was built and run before stages 1 and 2, because it carries straight back to the seam picture.

**What was built.** Each change is an option. The quick regression tests pass, and so do the slower ones, which rerun
studies against the published runs.

- `engine/metric.py` has a second way to cross a seam, `crossClock`. It is used for a spacetime whose regions share
  one clock, which is the option `commonClock`. The event is kept, and so is the momentum, taken as a covector. In
  the new region's own time, the time moves by the jump between the two regions' potentials. The momentum changes by
  the energy times that jump's gradient, in whatever direction the gradient points.
- The seam itself is placed in the shared time (`regionOf`, which `engine/flow.py`'s seam step now asks for). In the
  regions' own times, the seam is drawn with the bodies at moments about 0.3 s apart, for light past Jupiter, and in
  that time the seam moves about 5 km. Without this, light just across the seam could be counted as back on the side
  it had left.
- `engine/carried.py` gives each region's potential and its gradient (`clock`), including the tide's part. It has the
  option `commonClock` for the carried flow and for general relativity written in the carried flow's time
  (`FreeFallPN`). A body can now be white as well, with its river and its tide flowing out.

**A check at the seam.** If the two regions' metrics are one spacetime written in two times, the momentum that the
rule gives must carry the energy that the rule predicts, $H\,(1 + \partial_t\Delta\phi/c^2)$. At four points, on
three seams, it does, to within the error expected of each:

| Where | Jump in time | The momentum's direction changes by | The energy's difference from the rule's |
| --- | --- | --- | --- |
| A white body and a black one going round each other, 30,000 km off the line | 7.1 ms | 9.5 × 10⁻⁴ rad | 3 × 10⁻¹¹ |
| The same, 300,000 km off the line | 7.6 ms | 1.6 × 10⁻³ rad | 1 × 10⁻¹⁰ |
| Two black bodies going round each other, 30,000 km off the line | 0.38 ms | 3.8 × 10⁻³ rad | 1 × 10⁻⁶ |
| The Sun and Jupiter at periastron, 0.5 AU before Jupiter | 0.30 s | 6.1 × 10⁻⁵ rad | 3 × 10⁻⁹ |

The 3 × 10⁻⁹ is the drift of Jupiter's own clock against harmonic time, $(U_\odot + V^2/2)/c^2$. That drift is the
same all over Jupiter's region, so it turns nothing. The 10⁻⁶ for two black bodies is the size of the carried flow's
own error at the seam. There, the other body's tide is as large as the body's own pull, and the carried flow keeps
the tide only to first order.

**Light past Jupiter at 0.6 AU.** This is the test the stage was built for. `studies/eccentric_light.py` has three
more cases, its three cases crossed by one clock. With the rays' ends at the pages' 0.6 AU either side of Jupiter,
each ray crosses the seam between Jupiter's region and the Sun's, about 0.5 AU from Jupiter, on its way in and again
on its way out. The run is `logs/modelChecks/eccentricLight_2026-12-14_14-17-46/`, by the midpoint rule, with steps
of 0.002 and 0.001 of the distance to the nearest body.

| Case | Off GR at 1 R_J (µas) | At 10 R_J (µas) |
| --- | --- | --- |
| Corrected, Jupiter on a circle, each region keeping its own time | +200,202.9, +200,202.3 | +182,218.9, +182,218.7 |
| Corrected, $e = 0.5$, own times | +250,370.4, +250,369.8 | +227,459.9, +227,459.8 |
| The carried flow without its corrections, $e = 0.5$, own times | +250,418.7, +250,418.2 | +227,503.8, +227,503.6 |
| Corrected, Jupiter on a circle, one clock | +1.37, +0.78 | +0.71, +0.52 |
| Corrected, $e = 0.5$, one clock | +1.26, +0.73 | +0.72, +0.53 |
| The carried flow without its corrections, $e = 0.5$, one clock | +36.8, +36.2 | +33.1, +32.9 |

*Each cell gives the step 0.002 first, then 0.001. "Corrected" is general relativity's metric written in the carried
flow's time (`FreeFallPN`).*

- **It passes.** With one clock, the 200,000 to 250,000 µas falls to under a microarcsecond at the finer step: 0.73 to
  0.78 µas at 1 R_J, and 0.52 to 0.53 µas at 10 R_J.
- **What is left is mostly the step's.** Halving the step moves every row by about the same amount, 0.5 to 0.7 µas at
  1 R_J and 0.2 to 0.3 µas at 10 R_J, whichever way the seam is crossed. So that part comes from stepping along the
  path, not from the crossing. The quick check at the step 0.004 gave +3.81 and +2.44 µas for $e = 0.5$. Over the
  three steps the error falls a little faster than the step squared, and what would be left with no step at all is
  about 0.6 µas at 1 R_J and 0.5 µas at 10 R_J.
- **A finer step bears this out.** The one-clock cases were run again at the steps 0.001 and 0.0005
  (`EL_CASES='corrected, one clock'`, `logs/modelChecks/eccentricLight_2026-12-14_17-02-34/`). At 0.0005 they are
  +0.65 and +0.54 µas on the circle and +0.64 and +0.53 µas on the ellipse, at 1 and 10 R_J. Halving the step moved
  them by at most 0.14 µas. With no step at all, about 0.60 µas would be left at 1 R_J and 0.53 µas at 10 R_J. One
  Time or Many quotes the step 0.0005.
- **That is the same size as with no seam at all.** With the rays' ends at 0.3 AU, inside Jupiter's region, the
  corrected flow was +0.21 and −0.64 µas off at 1 R_J, at the same two steps (stage 1 of the earlier sessions,
  `notes/stage1-unrun-cases.md`). So the crossing adds nothing that this test can see at a microarcsecond.
- **The ellipse and the circle now agree,** to 0.1 µas at each step. With each region keeping its own time, the
  ellipse, where Jupiter moves 1.22 times as fast, was a quarter worse than the circle.
- **The control still misses,** by 33 to 37 µas, the same size as its 41 to 45 µas at 0.3 AU. Its light is not
  general relativity's, and the test still sees that.

**A white body beside a black one, moving.** `studies/white_black_moving.py` is new. It sends light across the seam
between a white body and a black one, each of a solar mass, 200,000 km apart and going round each other at 576 km/s.
In each region the metric is general relativity's, written in that region's free-fall time (`FreeFallPN`, with the
white body's river flowing out). Each ray is compared with general relativity's over 1.1 million km, from the same
event and in the same direction. Two black bodies, also going round each other, are the control. Every figure below
is the same at two steps, to within a couple of metres.

| Light, compared with general relativity's | White and black: own times | White and black: one clock | Two black: own times | Two black: one clock |
| --- | --- | --- | --- | --- |
| across the middle, 30,000 km off the line | 560 km, 9.3 × 10⁻⁴ rad | 6.4 km, 1.5 × 10⁻⁵ rad | 2,310 km, 3.8 × 10⁻³ rad | 4.6 km, 3.9 × 10⁻⁶ rad |
| across, 300,000 km off the line | 937 km, 1.5 × 10⁻³ rad | 32.5 km, 6.0 × 10⁻⁵ rad | 2,340 km, 3.8 × 10⁻³ rad | 23.9 km, 4.8 × 10⁻⁶ rad |
| at 45° to the seam | 362 km, 6.1 × 10⁻⁴ rad | 4.4 km, 1.7 × 10⁻⁵ rad | 3,240 km, 5.4 × 10⁻³ rad | 3.3 km, 9.8 × 10⁻⁶ rad |
| across the middle the other way | 573 km, 9.6 × 10⁻⁴ rad | 6.4 km, 1.5 × 10⁻⁵ rad | 2,310 km, 3.8 × 10⁻³ rad | 4.0 km, 5.3 × 10⁻⁶ rad |

*Each cell gives how far the ray ends from general relativity's, across its direction, and the angle between their
directions there.*

- **The times.** With each region keeping its own time, the white-and-black pair's light arrives 7.1 to 7.6 ms off,
  which is the jump in time at the seam, as at rest. With one clock it arrives 28 to 56 µs early, and the two black
  bodies' light 26 to 51 µs early. About 34 µs of that, on every ray, is each region's clock drifting against
  harmonic time at its body's rate, $(GM/D + V^2/2)/c^2$, which the conversion to harmonic time leaves out. Both
  regions drift alike, so the drift plays no part in the crossing. What is left is within 22 µs.
- **The crossing that carried flows have used fails for moving bodies,** black or white. It keeps the momentum along
  the seam and the energy in the seam's own frame, and the light is turned by 6 × 10⁻⁴ to 5 × 10⁻³ rad. This is the
  failure One Time or Many predicted for the white body beside a black one, and it happens for two black bodies too.
- **With one clock, the white-and-black pair comes about as near general relativity as the black pair does,** a few
  kilometres in 1.1 million. What is left is the carried flow's own error at the seam, where the other body's tide is
  as large as the body's own pull. With the tide carried more exactly (`tides='transported'`, which exists only for a
  black body; run at the coarser step alone), the black pair's light comes to within 1.2 to 16 km and 1 to 4 × 10⁻⁶
  rad, and its time, less the clocks' drift, to within 4 µs. So most of that error belongs to the flow, not to the
  crossing.
- **So a white body beside a black one does not fail once the bodies move, as long as harmonic time is carried across
  the seam.** At rest, carrying the static time was this rule's special case.

## Where the two routes should agree

These are the numbers on which the other session's results and this note's can be compared.

1. **The EP's −6 splits as −4 from the products and −2 from the binding.** Here it is the EP line, $-2\beta - 4c$. In
   the other note it is "the binding needs two sources".
2. **Clock rates added instead of multiplied** is the other note's check 6 and this study's rule K. With the binding
   kept, the EP's term is −2, not −6, and a pair's own orbit cannot see the difference. The other study's fast mass
   at 3,000 km/s past two Suns at rest is a third body, so it should see it. That makes it the right test there.
3. **The rulers not stretched** (the other note's check 6) **is the binding left out,** this study's rule 0. The pair's
   $A$ is then $-3 + 3\nu$, and model 2.3's source $q$ loses $\psi$.
4. **The pair along the line has 5 units:** 4 from body 2's moving potential changing as it accelerates, 1 from the
   binding, 0 from the products, and 0 from the accelerations in the delay (check D, and this study for the last).
   $A = -3 + \nu$ with everything kept (Part 4).
5. **The boost gives $g_{0i} = -4U v_i$ and $\psi_b = \tfrac32v^2U + (U/2)\big(v^2 - (\mathbf n\cdot\mathbf v)^2\big)$
   exactly** (part A). In model 3.3 these are its moving potentials, $4GMV/(rc^2)$, and the kinetic part of the
   source of $\chi$.
6. **$\chi$ round two Suns at rest, 200,000 km apart** (The Flow Corrected, and Seams: Where). It is about 80 to 140
   metres a second, within 2° to 7° of the flow in each body's own region, and up to 56° sideways behind the left body
   in the right body's flow. Both routes build the same metric, so both should rebuild these.
7. **Light along the line's direction, 0.2 $D$ from it** (Seams: Where):
   - two equal bodies: 1.8 m for every choice of stream with model 2.3, and 2.4 m with the simulation's seam;
   - ten to one: 11 m all in the heavy body's stream, and 42 m in two cases. In both of those the light body's stream
     is used round and behind the heavy body, where general relativity written in the same flow's time gives 4.6 m.
     The page puts the 42 m down, most likely, to the correction's grid. The wave picture offers a second reading for
     stage 1 to test: the light body's stream there is near its fold.
8. **The published figures that both must keep:**
   - the fast mass, 94 m with model 2.3 against 9.0 km with model 2.2;
   - the Moon's de Sitter turn, $k = -0.009$, with 2.7 cm left over 90 days;
   - light past moving Jupiter, 0.4 and 0.1 µas from general relativity (One Potential).

## The later stages

| Stage | What it builds | A pass looks like | Effort |
| --- | --- | --- | --- |
| 0 | The field law the waves need (`studies/streams_pair.py`) | L, T alone passes | done, in about 70 seconds |
| 1 | The carrier at rest. Each stream with its own $\chi_k$ table, from `studies/seam_unit_lapse.py`, over the whole plane. Light and the fast mass carried in stream 1 alone, in stream 2 alone, and with switches by the rule on surfaces that are not seams: planes at several angles, and spheres round each body. A ray straight down each stream's tail. The fold regions mapped from each wave's $q$. | Every choice within 1.8 m for two equal bodies. For ten to one, switching to the heavy body's stream behind it brings 42 m down towards 4.6 to 11 m, or else it doesn't, and the grid is the cause. | about half a day to build; about an hour to run, mostly the tables (about 50 minutes) |
| 2 | Moving streams on circles. Each branch of the turning flow as a stream, with its own $\chi$ table from the branch's lapse. Light past moving Jupiter, in each usable branch and with switches by the rule. | Within One Potential's 0.4 and 0.1 µas, whichever branch carries the light | one to two days |
| 3 | The common clock across the carried flow's seam, off circles. A new crossing in `engine/metric.py`'s `crossSeam`, as an option, keeping the published runs as they are: the time shifted by the jump, the energy changed by the jump's rate, and the momentum changed along the jump's whole gradient. Then `studies/eccentric_light.py` at the pages' 0.6 AU, where the rays cross the seam 0.5 AU from Jupiter. Then the white body beside a black one, moving, which the seams interlude has not run. | 200,000 µas falls to under 1 µas, as for rays that stay in Jupiter's region (stage 1 of the earlier sessions: under 1 µas at $e = 0.5$) | done, and it passed ("Stage 3" above). The two studies take about 40 and 10 minutes on 8 cores |
| 4 | Streams off circles in their own right. $S_k$ that changes with time, from rays out of rest far away; densities from continuity; the waves added on harmonic time; the carrier rule on eccentric orbits. | The fringes move with the bodies, and the carrier rule holds to the levels of stages 2 and 3 | several days to a week |

**How likely each is to pass.** These are judgements, not results, except for stage 3, which has been run.

- **Stage 1: likely, about four in five.** The whole-plane streams already give 1.8 m. At rest, the rule is the
  crossing rule plus a change of momentum along the switch surface, which is a change of coordinates.
- **Stage 2: likely, about two in three,** if each branch's $\chi$ table can be built where its branch is usable.
- **Stage 3: run, and it passed.** It had been judged about three in four, and the most useful stage. Each region of
  the corrected carried flow is general relativity's metric written in that region's time, so the covector rule is
  an exact change of coordinates, and the 200,000 µas went.
- **Stage 4: uncertain, about even.** Rays and folds that change with time are the hardest numerical work here.

## What it would mean for the main line

- **Stage 3 has passed,** so the seam picture can keep its one flow at each place and carry harmonic time across
  every seam. Four things follow:
  - the condition that the times must agree on a moving seam goes;
  - the corrected carried flow works off circles, across its seam as well as inside each region;
  - one potential is no longer needed for moving bodies, though it stays the neatest way for circles;
  - the white and black bodies work in motion too, to the carried flow's own error at the seam.

  The pages have been brought up to date, at the user's word:
  - One Time or Many gains a section on carrying one time across, with the Jupiter figures, and its white and black
    paragraph now gives the run;
  - White and Black gains a section, "In motion", which sets out the rule with its working in a derivation box, and
    gives the white-and-black run;
  - What Makes a Seam, What a Seam Means and the Seams overview no longer say that the times must agree on a moving
    seam;
  - One Potential's link to One Time or Many says what that page now holds. One Potential never said that one
    potential is the only way, so nothing else on it needed changing;
  - the Tools pages list the two studies, `FreeFallPN` and the new crossing.
- **The wave picture is then the reason the rule works, not a rival to the seam picture.** Both waves are drawn on one
  clock, so changing stream is changing the reference phase. A seam becomes a place where one chooses to change
  description, and nothing happens there.
- **The view that the model's open problems come back to seams** is borne out in part. The seam problems are
  problems of carrying each stream's own time, and the waves' single clock should remove them. The view is not borne
  out for the corrections. Those need the ball law, or its reading in the waves' terms, in either picture.

## Files

- `studies/streams_pair.py`: the first study. It imports `boosted` from `studies/field_from_bodies.py` (part A), and
  it copies check D's `finitePart` and its Lagrange equations from the `pn-term-split` branch, since check D is not
  yet on main.
- `logs/streamsPair/streamsPair_2026-12-14_11-31-22/summary.log`: its run.
- Stage 3:
  - `engine/metric.py`: `MetricCalculator.crossClock`, the crossing by one clock, and `regionOf`, which places the
    seam in the shared time;
  - `engine/flow.py`: the seam step asks `regionOf`, which is the old test unless the regions share a clock;
  - `engine/carried.py`: `CarriedSpacetime.clock`, the option `commonClock` there and in `FreeFallPN`, and white
    bodies;
  - `studies/eccentric_light.py`: three cases with one clock, and the setting `EL_CASES`, which runs only the cases
    whose names contain its text;
  - `studies/white_black_moving.py`: the white body beside a black one, moving;
  - their runs: `logs/modelChecks/eccentricLight_2026-12-14_14-17-46/`,
    `logs/modelChecks/eccentricLight_2026-12-14_17-02-34/` (the one-clock cases at the finer steps) and
    `logs/whiteBlackMoving/whiteBlackMoving_2026-12-14_14-31-11/`.
