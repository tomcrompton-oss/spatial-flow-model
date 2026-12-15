# Two flows at once, for moving bodies: a design note

December 2026. A working note, not a website page. Two Flows at Once (`docs/rabbit-holes/superposition.md` and the
pages under it) keeps each body's flow everywhere, as a stream with a density, and writes each stream as a wave.
Waves or Seams? found that it agrees with the seam picture on everything that can be measured. It also found three
limits: it is built only for bodies at rest, it adds a free constant, and it still needs a rule for which stream
carries a moving thing, which is "the seam under another name". The Waves and Harmonic Time
(`docs/rabbit-holes/waves-harmonic-time.md`, on the branch `pn-term-split`, PR #67, not yet merged) then found that
both waves are counted on one clock, general relativity's harmonic time.

This note asks how the wave picture could be taken to bodies that move, and what would make it more than a second
account of the seam picture. It covers eight things:

- how each stream would be built for a moving body, and how the two are added;
- a rule for what carries a moving thing, built from the waves alone, and how to test it;
- which of the moving-body corrections that models 2.3 and 3.3 copy from general relativity's metric the streams
  could supply;
- a first study, `studies/streams_pair.py`, which has been run;
- stage 1, the rule tried in the streams themselves for bodies at rest, which has been built and run;
- stage 2, the rule tried in streams that move, for bodies on circles, which has been built and run;
- stage 3, the rule tried in the seam picture, which has been built and run;
- stage 4, streams off circles, each worked out from its own body's path, which has been built and run, for light
  and for the waves.

The results of all five are below.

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

  Stage 1 has tested the rule in the streams themselves, for bodies at rest. With each stream written exactly in its
  own time, light and a fast mass come within 0.4 m and 0.9 m of general relativity's paths. That holds for all
  twelve carriers tried, wherever they change stream, and with a third, shorter step the worst of them come within
  5 cm. In the flow model's streams, what is left is the grid of the correction $\chi$. Where each body's stream
  carries round it, that is a few centimetres to 1.8 m for light. A fast mass that changes stream where the two grids
  differ most can be up to 900 m off.

  Stage 2 has tested the rule in streams that move: the two branches of One Potential's turning flow, for light past
  Jupiter on its orbit round the Sun. Whichever branch carries the light, and wherever it changes branch, the angle
  comes out the same to within 0.17 µas. It comes as near general relativity as One Potential's own light, except
  that light ending in the Sun's branch is up to 0.11 µas further off at 1 Jupiter radius, for a reason not yet
  found. Stage 2 also found a fault in `light_two_rays.py`, the study behind One Potential's light. It measured the
  model's two rays with the flow at two moments 1.5 to 1.9 seconds apart, but general relativity's with one. That alone
  put One Potential's light 0.61 and 0.50 µas further below general relativity than one observer would. At the user's
  word the study now measures both rays with one observer, and the pages that quote it have been corrected. One
  Potential's light is 1.0 and 0.4 µas off general relativity at the pages' step, where the pages said 0.4 and 0.1, and
  about 0.7 and 0.15 µas with the step's error taken out ("The measurement corrected", in stage 2).

  Stage 4 has built streams off circles. Each is worked out from its own body's path, for light past Jupiter on an
  ellipse round the Sun as well as on its circle. Wherever it carries the light, each stream follows paths it was not
  fitted to within 10⁻⁵ m/s, between the moments it was fitted at as well as at them. Whichever stream carries the
  light, and wherever it changes stream, the angle comes out the same to within 0.06 µas on both orbits, where
  stage 2's carriers agreed to within 0.17 µas. On the ellipse that rests on the finest pair of steps. From the
  coarser pair the carriers there agree to within 0.16 µas, about as closely as stage 2's. With each stream written
  exactly in its own time, every carrier comes within 0.05 µas of general relativity. On circles, the light that ends
  in the Sun's stream, which in stage 2 was up to 0.11 µas further off, is now within 0.04 µas of the light that
  Jupiter's stream carries all the way. That points to Jupiter's stream as stage 2 took it from the engine, and not to
  the rule. The densities and the waves are built too, for the waves pages' pair of bodies. On circles the fringes
  stand still in the frame that turns with the bodies, and on an ellipse they come back after each orbit, so the
  fringes move with the bodies and stage 4 passes. The streams' combined current, less the space each carries along
  with its body, points along Newton's pull about as closely as for bodies held still, with the same little swirl.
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
pull to within a degree or two, but they are 1% to 7% smaller and have a little swirl (Waves and Streams). Stage 4
found the same for bodies that move, once the current each stream carries along with its body is taken off. A flow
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
  The fringes move with the bodies. On circles they stand still in the turning frame. Stage 4 found both. The sum's
  current carries nothing, as the section above showed.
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
every place should have at least one. Stage 1 was to check that the two streams' fold regions do not overlap. It
sent light straight down each stream's tail instead ("Stage 1" below).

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

## Stage 1: the carrier at rest

Stage 1 was built and run after stage 3. It asks whether it matters which body's stream carries a thing past two
bodies held at rest, or where the thing changes from one stream to the other. The study is
`studies/streams_carrier.py`.

**What was built.**

- Each body's stream fills the whole plane. Its $S_k$ is exact, from the paths of `engine/two_centre.py`, and its
  correction $\chi_k$ is read from the grid of `studies/seam_unit_lapse.py`, 0.02 $D$ apart, which had already been
  built. With them each stream is general relativity's metric for bodies at rest, written in the stream's own time,
  with its clocks slowed only by their speed. This is the flow model's form of a stream.
- Behind the other body a stream has a tail, where its paths from the two sides meet. Each side keeps its own paths,
  and their $\chi$, across the line through the bodies as well. On that line the two sides' $\chi$ meet at a kink, so
  the grid is read there from each side's own rows. Read as a mirror image, as `seam_unit_lapse.py` reads it, the kink
  is smoothed away, and light straight down a tail did not settle as the step was halved: it was 211 m off at 2 ms and
  267 m off at 1 ms. Read from each side's own rows, it is 0.1 m off with the step's error taken out.
- The streams share one clock, so a thing changes stream by the rule of step 2, through stage 3's `crossClock`.
- There are twelve carriers:
  - either stream carries everything;
  - each body's stream carries on its own side of a line through the middle, at 90°, 45° or 20° to the line between
    the bodies;
  - each body's stream carries within 0.3 $D$ of it, and the other body's stream beyond;
  - the lines and the circles again, swapped, with each body's stream on the other body's side.

  For two equal bodies the line at 90° is a seam in the old sense, where the two streams' times agree all along it.
  None of the other lines or circles is.
- Light goes along six paths: `seam_unit_lapse.py`'s four, and one straight down each stream's tail. Masses at
  3,000 km/s go along `corrected_flow.py`'s two paths, past two equal bodies only, as there. The ten-to-one pair's
  escape speed 1.5 $D$ out is about 3,100 km/s, so the masses would be bound to it.
- Each path is measured from general relativity's, from the same start. The study gives two figures. One is at the
  same step as general relativity's path, as the pages give it. The other has the step's error taken out. Two steps
  are extrapolated to none (light at 2 and 1 ms, masses at 0.05 and 0.025 s). The result is measured from general
  relativity's path worked out by Runge and Kutta's rule, at 0.5 ms for light and 0.05 s for masses.
- The setting `STREAMS_FORM=exact` is a check with no grid. Each stream is then general relativity's metric written
  exactly in its own flow's time, $T_k = t + S_k/c^2$. It has no $\chi$, and its lapse is not 1
  (`seam_unit_lapse.py`'s `ExactTime`). If the rule is right, changing stream is then an exact change of coordinates.

**The run.** It is `logs/streamsCarrier/streamsCarrier_2026-12-14_18-42-42/`. It took 54 minutes on six cores,
shared with another session's study. At the step the pages use, 1 ms, it gives the pages' figures back:

- past two equal bodies, each stream alone is 1.76 and 1.78 m off (the pages' 1.8 m);
- for ten to one, the heavy body's stream alone is 11.3 m off (the pages' 11 m), and the light body's stream alone is
  41.8 m off (the pages' 42 m).

The check with no grid is `logs/streamsCarrier/streamsCarrier_2026-12-14_20-21-35/`, the same study run with
`STREAMS_FORM=exact`. It took 50 minutes, and it needs no tables. In it the light body's stream alone for ten to one
is 0.033 m off, where the run with the grid has it 46.897 m off. Scratch checks made before it, with the study's own
paths, gave the same figures for the carriers they tried.

**Light.** All the figures in this list have the step's error taken out.

- **With no grid, all twelve carriers are within 0.4 m of general relativity's path on all six paths,** and end
  within 0.024 ns of its harmonic time. Past two equal bodies they are within 0.08 m, except two on the path
  0.2 $D$ from the line: the line at 20°, which that path crosses at a glancing angle, is 0.15 m off, and the swapped
  circle round the right body 0.19 m. For ten to one they are within 0.15 m, except the line at 20° on the same
  path, which is 0.40 m off. A third step of 0.5 ms was tried for the two largest. Most of what is left in them is
  the part of the step's error that the extrapolation does not take out. Extrapolated from 1 ms and 0.5 ms, the line
  at 20° for ten to one is 0.03 m off, and the swapped circle round the right body 0.04 m.
- **With the flow model's streams, past two equal bodies,** the lines and circles that keep each body on its own
  stream's side are within 4.3 cm, on all six paths. Each stream alone, and the swapped carriers, are within
  0.62 m. The worst of them are where light runs along a stream's tail behind the other body. Along the path 0.2 $D$
  from the line they are 0.18 to 0.62 m off, and straight down a tail 0.11 to 0.16 m. Every path ends within
  0.017 ns of general relativity's harmonic time.
- **For ten to one,** the heavy body's stream everywhere is within 0.31 m on all six paths. The lines and circles that
  keep each body on its own stream's side are within 1.8 m. The light body's stream alone, and every swapped
  carrier, use the light body's stream round and behind the heavy body on the path 0.2 $D$ from the line. There they
  are 47 to 49 m off, and 8.2 to 9.9 m straight down that stream's tail close behind the heavy body. They end up to
  0.15 ns late, and every other path ends within 0.03 ns.

**Why the grid.** The study sets the grid's slope of $\chi$ against $\chi$ worked out directly, along the path
0.2 $D$ from the line.

- Past two equal bodies, each stream's grid is out by up to 0.07 m/s on its own side and in the middle. Just behind
  the other body it is out by 0.9 m/s.
- For ten to one, near the heavy body, the light body's stream's grid is out by 25 m/s on a slope of 5,500 m/s. The
  heavy body's stream's grid there is out by 0.2 m/s on a slope of 80 m/s.

Both grids are out by less than a percent of the slope, but the light body's stream has seventy times the slope
round the heavy body. With no grid, the same light is 0.033 m off. So the pages' 42 m is the correction's grid, as
Seams: Where judged it most likely to be. It is not the light body's stream being near its fold.

**Masses.** These are past two equal bodies, with the step's error taken out.

- **With no grid, both masses end within 0.9 m of general relativity's paths, over about 800,000 km, whichever of
  the twelve carriers takes them.** The mass that passes between the bodies is within 0.27 m. The mass along the
  line is 0.59 to 0.90 m off where the left body's stream takes it past the left body, and 0.03 to 0.11 m off where
  the right body's stream does. A third step of 0.0125 s was tried for the largest, the circle round the left body.
  Most of its 0.90 m is the part of the step's error that the extrapolation does not take out. Extrapolated from
  0.025 s and 0.0125 s, it is 0.03 m off.
- **With the flow model's streams,** the mass that passes between the bodies is 21 to 118 m off where the left body's
  stream carries it past the left body, and 180 to 277 m off where the right body's stream does. The mass along the
  line is 83 to 165 m off with ten of the carriers.
- **The two circles round the left body put the mass along the line 869 and 898 m off.** Following the path shows
  why:
  - Coming in through the right body's stream's tail, the mass picks up a sideways drift of 0.85 m/s by the time it
    reaches the circle. The left body's pull then about doubles it: by the time the mass leaves the circle it is
    1.8 m/s more than the left body's stream gives over the same stretch.
  - Within 0.3 $D$ of the left body, the right body's stream gives a drift of about the same size the other way,
    1.4 m/s more than the left body's stream gives there.
  - Kept in the right body's stream, the two nearly cancel, and the path ends 113 m off.
  - A change of stream on the circle keeps only one of them. The path ends 898 m off one way with the left body's
    stream inside the circle, and 869 m off the other way with the right body's.

  That stretch is where the right body's stream's grid is out by 0.9 m/s, more than ten times the left body's. With
  no grid the same two carriers are 0.90 and 0.07 m off.
- **The extrapolation holds.** For circle left and line 90, the path was also run at 0.0125 s. The step's error falls
  by a factor of 4.01 each time the step is halved, and the two extrapolations agree to within 1.3 m. General
  relativity's path by Runge and Kutta's rule moves by 1 mm when its step is halved.
- **The change of stream itself is exact.** A mass at 3,000 km/s was changed from one stream to the other by the rule
  at 28 places, on both circles and on the slanted lines. Its velocity in harmonic time is kept to 0.0001 m/s. With
  the grid, the two streams give the same motion energies up to 3 × 10⁵ J/kg apart, 3 × 10⁻¹² of its rest energy.
  That difference is the grids', not the rule's.
- For the masses the time at the end is not a clean test. It holds the path's error along its length, and 100 m at
  3,000 km/s is 33 µs.

**The pass marks.** The table of stages asked for two things. One was every choice within 1.8 m past two equal
bodies. The other was for ten to one: that the heavy body's stream behind it bring the 42 m down towards 4.6 to
11 m, or else that the grid be the cause.

- **Past two equal bodies,** every carrier is within 0.62 m of general relativity's light path with the step's error
  taken out, and within 0.2 m with no grid. At the pages' step of 1 ms not every carrier is within 1.8 m; the line
  at 20°, for one, is 23 m off. That figure is mostly the step's own error. The step's error is not the same for
  every carrier, and it falls as the square of the step.
- **For ten to one,** the heavy body's stream round and behind it brings the 42 m down. It is 1.0 to 1.8 m with the
  step's error taken out, and 7.5 to 38 m at the pages' step. The 42 m itself is the grid's.
- **So stage 1 passes on both.** The rule is exact at rest. What is left in the flow model's streams is the grid of
  $\chi$, and it matters far more for a fast mass than for light.

**What it did not do.** The table asked for the fold regions to be mapped from each wave's measure $q$. That was not
done. Each side of a tail keeps its own paths, so a stream can carry a thing down its own tail. The study sends light
straight down each tail instead. With no grid, that light is within 0.14 m of general relativity's with every
carrier, so on these paths no stream had to be avoided. The map would still say where each wave leaves its ray
limit. That matters to the waves, but not to what carries a thing.

## Stage 2: moving streams on circles

Stage 2 was built and run after stages 3 and 1. It asks stage 1's question for bodies that move. Does it matter
which body's stream carries light past Jupiter on its orbit round the Sun, or where the light changes from one stream
to the other? The study is `studies/streams_turning.py`.

**What was built.**

- The streams are the two branches of the turning flow with Jacobi's constant 0, which is the flow of One Potential's
  model 3.2. That flow is steady in the frame that turns with the Sun and Jupiter. Each of its paths ends on the Sun
  or on Jupiter, and the paths that end on one body make that body's stream. Each stream's time is
  $T_k = t + S_k/c^2$, where $t$ is harmonic time and $S_k$ is the stream's action, counted from its own body.
- The engine's table of the turning flow stops 3 AU from each body. In it the Sun's paths do not reach Jupiter, so
  One Potential's light is carried by Jupiter's stream all the way. The study takes the table out to 6 AU, so that
  the Sun's stream reaches the light too. Near the light, Jupiter's stream is the same in both tables.
- The Sun's stream cannot carry light past Jupiter itself. Its paths stop within about 7 Jupiter radii of Jupiter,
  where Jupiter pulls harder than the Sun, and Jupiter's pull turns them by about 2° at 0.1 AU from Jupiter and by
  20° at 0.01 AU. So in every carrier Jupiter's stream carries the light past Jupiter, and the Sun's stream carries
  it only further out.
- Each stream comes in two forms. In the exact form it is general relativity's first post-Newtonian metric, written
  in the stream's own time with its lapse kept (`engine/carried.py`'s `FreeFallTurning`). This stands in for a
  perfect $\chi$ table: $\chi$ would move the lapse into the flow, which changes the time but not the spacetime. In
  the flow form the stream is model 3.2, One Potential's flow model with space curved.
- Light changes stream by the rule, through stage 3's `crossClock`. There are nine carriers:
  - Jupiter's stream carries the light all the way;
  - the light changes stream on one potential's own seam, which these rays cross about 0.4 AU before Jupiter;
  - the Sun's stream carries it beyond 0.5, 0.3, 0.2 or 0.1 AU of Jupiter, and Jupiter's stream within, on circles
    that move with Jupiter;
  - the Sun's stream carries it before a line 0.3 AU short of Jupiter, square to the rays or at 45° to them, or after
    a line 0.3 AU past Jupiter.

  Only one potential's seam is a seam in the old sense, where the two streams' actions, offset to agree at the saddle
  between the bodies, are equal. None of the circles or lines is.
- The test is `studies/light_two_rays.py`'s, from One Potential. It is the angle at one observer between a ray that
  passes Jupiter at 1 or 10 Jupiter radii and one that passes it at 100, with the emitters and the observer 0.6 AU
  either side of Jupiter, less general relativity's angle. Each ray is aimed to reach the observer to within 1 cm,
  which moves the angle by at most 0.01 µas. The steps are 0.002, 0.001 and 0.0005 of the distance to the nearest
  body, by the midpoint rule, as there; the pages' angles are at 0.0005. Each angle is extrapolated to no step from
  the last two.
- One observer measures both rays, moving with its stream's flow when the reference ray arrives, as general
  relativity's angle already assumed. `light_two_rays.py` then measured each of the model's rays with the flow when
  that ray arrived. "One observer for both rays", below, explains why that matters.

**The first try, and the curl.** The first version took each stream's flow from the table's path directions, as the
engine does. A quick look at the step 0.002 showed three things.

- Jupiter's stream all the way gave back the earlier runs' angles: +3.04 and +3.23 µas in the exact form, and
  +2.57 µas at 10 Jupiter radii in the flow form, as One Potential's run has it at that step.
- A change from the Sun's stream to Jupiter's before Jupiter, on one potential's seam or on the line at 45°, moved
  the angle by 1.5 to 2.7 µas, by the same amount in both forms.
- With the Sun's stream beyond 0.3 AU of Jupiter, before Jupiter and after it, the angle moved by about 300 µas.
  Beyond 0.1 AU it moved by 990 to 1,660 µas. Again it moved by the same amount in both forms.

The cause is the table, not the rule. In the lab the turning flow is a gradient, so it has no curl. The table's flow,
though, runs straight between the table's columns, so it has a curl, and a curl turns light, by $1/c$ times the curl's
integral along the ray. Round Jupiter the Sun's table's columns are 0.016 AU apart. Integrated along the rays, the
curl of the Sun's stream's table predicts about +335 and +312 µas for the circle at 0.3 AU. The rays found +302 and
+285 µas.

**A smooth fit to each table, which did not settle.** The second version made each stream's flow minus the gradient
of a smooth fit to its action: a bicubic in distance and angle round the stream's body, through the table's values of
$S_k$ and its slopes (`SmoothAction`). Its flow has no curl, and the stream's clock agrees with its flow exactly. It
passed its first checks.

- Beyond 0.3 AU of Jupiter its flow is within 0.3 m/s of the table's, in either stream.
- Round squares near Jupiter it has no circulation. The table's flows in Jupiter's stream have a little, 1 to
  5 × 10⁻¹³ per second over the square's area, which would turn light by well under 0.1 µas. An earlier check by
  differences had suggested more than that in Jupiter's stream, enough to hide a few µas in One Potential's angles.
  That was the check's own error.
- At four switches, 0.1 to 0.5 AU from Jupiter, the rule's momentum carries the energy that the rule predicts to
  within 7 × 10⁻¹³, as at stage 3. The time jumps by 0.29 to 0.32 s, and the light's momentum, as each stream
  describes it, turns by 11 to 13 arcseconds.

But its angles did not settle as the step was halved. With Jupiter's stream all the way, at 10 Jupiter radii, they
went +8.7, −10.1 and +1.9 µas at the three steps, where the table's flows had given +3.2, +0.1 and −0.2. The fit's
second derivatives jump from one cell to the next, nearly all at its columns, where its slopes round the body are
central differences. Close to Jupiter the jumps reach 6 × 10⁻⁸ per second, 500 times the table's flow's. The force
on the light jumps with them, and the midpoint rule's error from such a jump is all of one sign, so it does not fall
as the step squared.

**The Sun's stream fitted to its own paths.** So the final version fits only the Sun's stream, and fits it to the
Sun's own paths rather than to its table. Jupiter's stream keeps the engine's flow, as in One Potential. Near the
light its table's columns are close together, so its flow's jumps are small and its curl is negligible, and its
angles settle as the step is halved.

- 2,400 of the Sun's paths are traced as the table's are, out from the Sun, but from 0.6 AU short of Jupiter's
  distance the steps are a hundredth of the table's. A path counts only until it comes within 0.03 AU of Jupiter,
  because Jupiter turns the paths that come nearer so far that they cross the others.
- In two boxes round the light, from 0.08 to 0.62 AU before Jupiter and after it, a Chebyshev series in $x$ and $y$
  is fitted to the paths' $S_0$ and its gradient (`StripAction`). The series is smooth, so its flow has no curl and
  no jumps.
- On paths it was not fitted to, its gradient is within 10⁻⁵ m/s, and it keeps Bernoulli's equation,
  $\partial_t\phi + |\nabla\phi|^2/2 = U$, to 10⁻¹⁸ of $c^2$. Every part of both boxes has paths in it. The Sun's
  table's flow is 0.02 to 0.1 m/s from the fit beyond 0.4 AU of Jupiter, but up to 33 m/s at 0.08 to 0.2 AU, where
  the table holds little of Jupiter's pull.
- At the same four switches the rule's momentum carries the energy that the rule predicts to within about 10⁻¹²,
  with the same jumps in time and the same turns.
- At coarser steps (0.01, 0.005 and 0.0025, in the exact form), the difference between the Sun's stream beyond
  0.1 AU of Jupiter and Jupiter's stream all the way fell by a factor of four each time the step was halved, as the
  midpoint rule's error does. At the step 0.02 it had been 305 to 342 µas.

**The run.** The nine carriers in both forms, with general relativity's rays, at the three steps, took 40 minutes
on eight processes (`logs/streamsTurning/streamsTurning_2026-12-15_09-43-21/`). Every ray reached the
observer to within 1 cm. Each carrier's three rays reach the observer in the same stream. It is Jupiter's for
Jupiter's stream all the way, one potential's seam and the two lines short of Jupiter. It is the Sun's for the
circles and the line past Jupiter.

**One observer for both rays.** The run before this one, `…_08-47-51/`, traced the same rays, identical to the last
digit, but measured them as `light_two_rays.py` did. Its carriers fell into two groups, by the stream the light was
in when it reached the observer. Light that ended in the Sun's stream came out 0.62 to 0.69 µas above light that
ended in Jupiter's at 1 Jupiter radius, and 0.32 to 0.39 µas above it at 10. That held in both forms, wherever the
light changed stream. The cause was the measurement, not the streams.

- `light_two_rays.py` measured each of the model's rays with the flow at the observer when that ray arrived. It
  measured both of general relativity's rays with one velocity, the flow when the reference ray arrived.
- The near rays arrive 1.9 s (1 Jupiter radius) and 1.5 s (10) after the reference ray. Jupiter's stream moves with
  Jupiter, so at the observer's fixed place its flow changes meanwhile by 9 × 10⁻⁴ and 7 × 10⁻⁴ m/s. That turns the
  near ray's measured direction by 0.61 µas and 0.50 µas. The Sun's stream changes there by only 5 × 10⁻⁵ and
  4 × 10⁻⁵ m/s, which turns it by 0.03 µas.
- This study now measures both rays with one observer. Measuring each of general relativity's rays with the flow
  when its own model ray arrives instead gives the same angles, to within 0.001 µas
  (`stage2-checks/observer_check.py`).
- Only the measurement changed. Every carrier that ends in Jupiter's stream moved up by 0.61 and 0.50 µas, and every
  one that ends in the Sun's by 0.03 µas. The figures in the parts above were measured the old way. They compare
  carriers that end in the same stream, or differ by far more than 0.6 µas, so they stand.

**Light.** Each angle less general relativity's, in µas, measured with one observer and extrapolated to no step from
the two finest steps:

| Carrier | Exact, 1 $R_J$ | Exact, 10 $R_J$ | Flow, 1 $R_J$ | Flow, 10 $R_J$ |
| --- | --- | --- | --- | --- |
| Jupiter's stream all the way | −0.134 | +0.239 | +0.720 | +0.192 |
| One potential's seam | −0.122 | +0.259 | +0.720 | +0.213 |
| The Sun's stream beyond 0.5 AU of Jupiter | −0.018 | +0.085 | +0.830 | +0.062 |
| The Sun's stream beyond 0.3 AU | −0.063 | +0.132 | +0.810 | +0.087 |
| The Sun's stream beyond 0.2 AU | −0.095 | +0.133 | +0.787 | +0.103 |
| The Sun's stream beyond 0.1 AU | −0.097 | +0.127 | +0.804 | +0.104 |
| The Sun's stream before a line 0.3 AU short of Jupiter | −0.119 | +0.250 | +0.746 | +0.218 |
| The same line at 45° | −0.131 | +0.244 | +0.726 | +0.181 |
| The Sun's stream after a line 0.3 AU past Jupiter | −0.082 | +0.113 | +0.785 | +0.066 |

- **Where the light changes stream barely matters.** Every carrier agrees with every other to within 0.12 µas at
  1 Jupiter radius and 0.17 µas at 10, in both forms. The four carriers whose light ends in Jupiter's stream agree to
  within 0.04 µas. These differences have settled: extrapolated instead from the two coarser steps, they move by at
  most 0.06 µas.
- **Light that ends in the Sun's stream is a little different.** On the four circles and the line past Jupiter, it
  comes out 0.04 to 0.12 µas above the light that Jupiter's stream carries all the way at 1 Jupiter radius, and
  0.09 to 0.15 µas below it at 10, in both forms. At 1 Jupiter radius, in the exact form, the difference grows with
  the circle, from 0.04 µas at 0.1 AU to 0.12 µas at 0.5 AU. The cause is not known. In the exact form both streams
  are general relativity, each written in its own time, so where the light changes stream should not matter. The
  one exception is the small curl that Jupiter's stream's flow keeps from the engine's table, and that is the first
  thing to check.
- **The flow form is 0.72 to 0.83 µas off general relativity at 1 Jupiter radius, and 0.06 to 0.22 µas at 10.**
  Extrapolated instead from the two coarser steps, these move by at most 0.08 µas.
- **The exact form is −0.13 to −0.02 µas off at 1 Jupiter radius, and +0.09 to +0.26 µas at 10, but these have not
  settled.** Extrapolated from the two coarser steps instead, they are +0.36 to +0.44 µas and −0.50 to −0.35 µas.
  The exact form is general relativity, so this is the method's own error, and it is known only to about half a µas.
  One Potential's runs show the same. General relativity written in the turning flow's time, measured with one
  observer, is +0.21 and +0.35 µas off at the step 0.0005, and −0.01 and +0.18 µas at 0.00025
  (`notes/review/scratch/audit28/`, with the 0.61 and 0.50 µas taken out).

**The pass mark.** The table of stages asked for the light to be within One Potential's 0.4 and 0.1 µas of general
relativity, whichever branch carries it.

- Those are One Potential's angles at the step 0.0005, +0.37 and −0.13 µas, measured as `light_two_rays.py` then
  measured them. One Potential's light reaches the observer in Jupiter's branch, so they carry the same −0.61 and −0.50
  µas (`stage2-checks/observer_others.py`). With one observer, One Potential's model 3.2 is +0.98 and +0.37 µas off at
  that step, as the study's rerun has since found. Extrapolated to no step from it and the step 0.00025, it is +0.71 and
  +0.15 µas. In this study the flow form on one potential's seam, which is model 3.2 with the Sun's stream fitted, comes
  out +0.72 and +0.21 µas. So, measured the same way, the pass mark is about 0.7 and 0.2 µas.
- In the flow form every carrier is within 0.15 µas of One Potential's own angle. At 10 Jupiter radii every carrier
  is as near general relativity as One Potential's, to within 0.01 µas, and the light that ends in the Sun's stream
  is 0.11 to 0.15 µas nearer. At 1 Jupiter radius the light that ends in the Sun's stream is 0.07 to 0.11 µas
  further off, and the rest is within 0.03 µas of One Potential's.
- In the exact form every carrier is within 0.26 µas of general relativity, inside the method's own error.
- **So stage 2 passes, all but 0.11 µas.** Whichever stream carries the light, and wherever it changes, the light
  comes as near general relativity as One Potential's does. The exception is at 1 Jupiter radius, where the light
  that ends in the Sun's stream is up to 0.11 µas further off. That is the difference left open above, a ninetieth of
  the radio telescopes' 10 µas.

**The same measurement elsewhere.** `light_two_rays.py` and `eccentric_light.py` (through `light_two_rays.py`'s
`measured`) measured the same way, and some of their figures are on the pages
(`stage2-checks/observer_others.py`).

- One Potential's model 3.2 on the One Potential page, 0.4 and 0.1 µas, moves by 0.61 and 0.50 µas, as above. It
  becomes about 1.0 and 0.4 µas at the page's step, and about 0.7 and 0.1 to 0.2 µas with the step's error taken out.
  It still passes, by far, against the radio telescopes' 10 µas.
- Model 3.C on the same page, 9.1 and 23.4 µas, moves by 0.13 and 0.11 µas. The carried flow moves by 0.02 µas.
- `eccentric_light.py` at its own 0.3 AU, where the rays stay in Jupiter's region, moves by 0.77 to 0.82 µas at
  1 Jupiter radius and 0.65 to 0.70 µas at 10. At the pages' 0.6 AU, where stage 3's figures come from, the observer
  is in the Sun's region, and they move by only 0.02 µas. That is well inside the 0.14 µas by which One Time or Many
  says halving the step moves them.
- One Time or Many and Part 3's Conclusion quote One Potential's figures too. The Conclusion, Carrying the Flow and
  The Turning Flow, Curved quote the turning flow's 9.1, 23.2 and 23.4 µas, which move by 0.11 to 0.13 µas.
- At the user's word the two studies have since been corrected and run again, and the pages brought up to date ("The
  measurement corrected", next).

**The measurement corrected.** At the user's word, `light_two_rays.py`'s `measured` now has one observer measure both
rays, moving with the model's flow at the observer when the reference ray arrives. It stops if a near ray reaches the
observer in another region than the reference ray, and none did. `eccentric_light.py` measures through it. The summary
now gives the step and the integrator, and the angles to three decimals. Only the measurement changed: the rays are
traced as before. The studies were run again at the pages' 0.6 AU, and so was general relativity in one potential's time
at 2 AU. Each angle less general relativity's, in µas:

| Case | Step | Before, at 1 and 10 $R_J$ | One observer, at 1 and 10 $R_J$ |
| --- | --- | --- | --- |
| One potential, model 3.2 | 0.0005 | +0.37, −0.13 | +0.982, +0.369 |
| One potential, model 3.2 | 0.001 | +1.10, +0.35 | +1.71, +0.86 |
| The turning flow, flat (3.B) | 0.0005 | −9.35, +23.24 | −9.223, +23.346 |
| The turning flow, space curved (3.C) | 0.0005 | −9.11, +23.44 | −8.984, +23.547 |
| The carried flow corrected, one clock, Jupiter on a circle | 0.0005 | +0.646, +0.540 | +0.664, +0.554 |
| The same, Jupiter on the ellipse | 0.0005 | +0.641, +0.529 | +0.663, +0.547 |
| General relativity in one potential's time, rays 2 AU long | 0.002 | −12.58, −3.99 | −12.49, −3.92 |

- **Each moved by what the change in the flow at the observer predicted,** to within the figures given
  (`stage2-checks/observer_others.py` and `observer_2au.py`). Jupiter held still moved by under 0.01 µas, and the
  carried flow's 200,000 µas by −0.04 to +0.02 µas.
- **The pages now give the new figures:**
  - One Potential: the turning flow with space curved (3.C) is 9.0 and 23.5 µas off, where the page said 9.1 and 23.4,
    and one potential is 1.0 and 0.4 µas off, where it said 0.4 and 0.1. General relativity at 2 AU is 12 µas off, where
    it said 13;
  - One Time or Many: one potential is 1.0 and 0.4 µas off, "within a millionth" of a second of arc where the page said
    "within half a millionth". The corrected carried flow with one clock is 0.66 and 0.55 µas off, on the circle and on
    the ellipse, where it said 0.65 and 0.54, and 0.64 and 0.53;
  - Part 3's Conclusion, Carrying the Flow, The Turning Flow and The Turning Flow, Curved: the turning flow is 23.3 and
    23.5 µas off at 10 Jupiter radii, where they said 23.2 and 23.4, and 9.0 at 1, where the last said 9.1. Part 3's
    Conclusion gives one potential 0.4 µas, where it said 0.1;
  - the Conclusion: 0.4 µas, where it said 0.1.
- **Every test passes or fails as before.** One potential's 1.0 µas at 1 Jupiter radius is a tenth of the radio
  telescopes' 10 µas. The turning flow's 23.5 µas at 10 Jupiter radii still fails, by more than twice it.
- **The step.** Halving it from 0.001 to 0.0005 moves one potential by 0.73 and 0.49 µas, as it did before. The audit's
  run at 0.00025 (`notes/review/scratch/audit28/`), with the 0.61 and 0.50 µas taken out, gives +0.78 and +0.20 µas. So
  halving the step again would move the pages' figures by about 0.2 µas, and with the step's error taken out they are
  about 0.71 and 0.15 µas. The pages keep their step, so their figures are as settled as before.
- **Not run again.** One Time or Many's 200,202 and 182,219 µas, with each region's own time, and its 36 µas without the
  corrections come from `logs/modelChecks/eccentricLight_2026-12-14_14-17-46/`. One observer moves them by 0.02 µas,
  which their rounding does not show, so they stand. `eccentric_light.py`'s own 0.3 AU figures, which no page quotes,
  rise by 0.77 to 0.82 µas at 1 Jupiter radius and 0.65 to 0.70 µas at 10. `notes/stage1-unrun-cases.md` now gives them
  estimated, without a rerun. At the finer step they are still under a microarcsecond.
- **The runs.** `logs/modelChecks/lightTwoRays_2026-12-15_17-02-15/` is the pages' run, at the step 0.0005, 14 minutes
  on eight cores. `…_16-29-41/` traced the same rays and printed two decimals, which left two of the pages' figures,
  23.35 and 23.55 µas, unclear to round. `…_16-15-59/` is the step 0.001, and `…_16-56-39/` is general relativity in one
  potential's time at 2 AU (`notes/review/scratch/moving-streams/observer-fix/grt.py`).
  `logs/modelChecks/eccentricLight_2026-12-15_16-15-59/` is the one-clock cases at 0.001 and 0.0005, 45 minutes on eight
  cores beside the others. No worker processes were left.

**What it did not do.** The table of stages planned a $\chi$ table for each branch, from the branch's lapse. The
exact form stands in for a perfect one, so the rule has been tested without one. Building the tables, and checking
them against $\chi$ worked out directly, is left for later. Stage 1 found that the grid of $\chi$ is what limits the
streams there. Nor has the stage found why light that ends in the Sun's stream differs by about 0.1 µas.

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
flow's time (`FreeFallPN`). These were measured as `light_two_rays.py` measured before stage 2's correction. With one
observer each is 0.01 to 0.02 µas higher.*

- **It passes.** With one clock, the 200,000 to 250,000 µas falls to under a microarcsecond at the finer step: 0.73 to
  0.78 µas at 1 R_J, and 0.52 to 0.53 µas at 10 R_J. Measured with one observer, these are 0.75 to 0.80 µas and 0.53 to
  0.55 µas (`logs/modelChecks/eccentricLight_2026-12-15_16-15-59/`).
- **What is left is mostly the step's.** Halving the step moves every row by about the same amount, 0.5 to 0.7 µas at
  1 R_J and 0.2 to 0.3 µas at 10 R_J, whichever way the seam is crossed. So that part comes from stepping along the
  path, not from the crossing. The quick check at the step 0.004 gave +3.81 and +2.44 µas for $e = 0.5$. Over the
  three steps the error falls a little faster than the step squared, and what would be left with no step at all is
  about 0.6 µas at 1 R_J and 0.5 µas at 10 R_J.
- **A finer step bears this out.** The one-clock cases were run again at the steps 0.001 and 0.0005
  (`EL_CASES='corrected, one clock'`, `logs/modelChecks/eccentricLight_2026-12-14_17-02-34/`). At 0.0005 they are +0.65
  and +0.54 µas on the circle and +0.64 and +0.53 µas on the ellipse, at 1 and 10 R_J. Halving the step moved them by at
  most 0.14 µas. With no step at all, about 0.60 µas would be left at 1 R_J and 0.53 µas at 10 R_J. Measured with one
  observer (`…_2026-12-15_16-15-59/`), they are +0.66 and +0.55 µas on the circle and on the ellipse. Halving the step
  moves them by at most 0.13 µas, and with no step about 0.62 to 0.63 µas would be left at 1 R_J and 0.55 to 0.56 µas at
  10 R_J. One Time or Many quotes these, at the step 0.0005.
- **That is the same size as with no seam at all.** With the rays' ends at 0.3 AU, inside Jupiter's region, the
  corrected flow was +0.21 and −0.64 µas off at 1 R_J, at the same two steps (stage 1 of the earlier sessions,
  `notes/stage1-unrun-cases.md`). Measured with one observer it would be about +1.03 and +0.18 µas, against about
  +1.28 and +0.75 µas here. So the crossing adds nothing that this test can see at a microarcsecond.
- **The ellipse and the circle now agree,** to 0.1 µas at each step. With each region keeping its own time, the
  ellipse, where Jupiter moves 1.22 times as fast, was a quarter worse than the circle.
- **The control still misses,** by 33 to 37 µas, the same size as its 41 to 45 µas at 0.3 AU (41 to 46 µas with one
  observer). Its light is not general relativity's, and the test still sees that.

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

## Stage 4: streams off circles

Stage 4 asks stage 2's question for bodies that are not on circles. On circles each stream was a branch of the
turning flow, which is steady in the frame that turns with the bodies, so it could be read off a table. Off circles
no frame makes the flow steady, and each stream has to be worked out from its own body's path. The study is
`studies/streams_eccentric.py`. The densities and the waves, which the table of stages also puts in stage 4, are
`studies/streams_waves.py` ("The waves", below).

**What was built.**

- A body's stream is the flow whose clocks all reach the body showing harmonic time. Its action $S_k$ is 0 all along
  the body's path, and it keeps the Hamilton–Jacobi equation, $\partial_t S = \tfrac12|\nabla S|^2 - \Phi$, where
  $\Phi = \sum GM/r$. Its flow is $\mathbf u = -\nabla S$, and its time is $T_k = t + S_k/c^2$, as in stage 2.
- Its paths are the flow's, followed back in time from the body. One path arrives at the body at each moment from
  each direction. Because $S$ is 0 along the body's path, every path arrives with $H - \mathbf p\cdot\mathbf V = 0$,
  where $\mathbf V$ is the body's velocity and $H = \tfrac12|\mathbf p|^2 - \Phi$. Close to the body this fixes the
  path's speed relative to the body, $\tfrac12|\mathbf w|^2 = \Phi + \tfrac12|\mathbf V|^2 - \mathbf A\cdot\mathbf d$,
  where $\mathbf A$ is the body's acceleration and $\mathbf d$ is the place measured from the body. A small term is
  added for the time the path takes to fall in. On circles these are the turning flow's paths with Jacobi's constant 0,
  which were stage 2's streams.
- The paths start 1,000 km from Jupiter's centre and a million km from the Sun's. They are followed by fourth-order
  Runge–Kutta, with places and velocities measured from the body. With places measured from the Sun, their rounding
  alone puts Jacobi's constant off by thousands of m²/s².
- Close to the body, $S$ is the action of the body's own inflow, which is worked out exactly. The rest,
  $R = S - S_{\text{near}}$, is fitted by least squares to the paths' $S$ and its gradient. Round Jupiter, out to
  0.1 AU, it is a Chebyshev series in the log of the distance, of Fourier series in the angle. Along the light it is a
  Chebyshev series in $x$ and $y$, in one box before Jupiter and one after it. The Sun's stream has only the boxes, from
  0.08 AU of Jupiter outwards, as in stage 2. Of each family of paths, 15% are held back to check the fits.
- Each fit is made at three moments: 30 s before the light sets out, halfway across, and 30 s after it arrives.
  Between them it is taken by the quadratic through all three, with the places measured from the body. The flow is
  minus the fit's gradient, so it has no curl, and the rate of the stream's time at a fixed place is the fit's own.
- Each stream comes in stage 2's two forms. In the exact form it is general relativity's first post-Newtonian metric,
  written in the stream's own time with the time's rate the fit's own. So it is general relativity in some time,
  however well the fit follows the true stream. In the flow form it is model 3.2 on the stream's flow. Light changes
  stream by the rule, through `crossClock`, as in stage 2. The carriers are eight of stage 2's nine. One potential's
  seam is left out, because off circles there is no one potential to have a seam.
- The bodies are on stage 2's circles, to compare with stage 2, or on stage 3's ellipse. There $e = 0.5$, the Sun is
  held still, and Jupiter passes periastron as the light passes it, moving 1.22 times as fast as on its circle.
  Jupiter's acceleration is then not the Sun's pull at Jupiter, and the difference leaves a uniform field of about
  2 × 10⁻⁷ m/s² in Jupiter's frame.

**The streams checked.** On circles the streams can be compared with stage 2's, and on both orbits with paths they
were not fitted to.

| Check | Jupiter's stream | The Sun's stream |
| --- | --- | --- |
| Circles: against the paths held back, at each moment fitted | flow within 2 × 10⁻⁶ m/s, $S$ within 3,000 m²/s | flow within 4 × 10⁻⁵ m/s, $S$ within 5,000 m²/s |
| Circles: against stage 2's | the table's flow: within 2.8 × 10⁻⁵ m/s round Jupiter and 1.2 × 10⁻⁴ m/s along the light, half the points within 8 × 10⁻⁷ and 8 × 10⁻⁶ m/s (first build) | `StripAction`'s flow: within 2.5 × 10⁻⁵ m/s along the light, 99% of the points within 4 × 10⁻⁶ m/s, and within 1.6 × 10⁻⁶ m/s at the observer |
| Ellipse: against the paths held back, at each moment fitted | flow within 1 × 10⁻⁶ m/s, $S$ within 3,000 m²/s | flow within 2 × 10⁻⁵ m/s, $S$ within 20,000 m²/s |
| Ellipse: against new paths, between the moments fitted and at them | round Jupiter, 99% within 4 × 10⁻⁶ m/s; in the boxes, within 6 × 10⁻⁶ m/s (first build) | before Jupiter, within 7.5 × 10⁻⁶ m/s; beyond it, 99% within 2 × 10⁻⁶ m/s |

*The rows on paths held back are the full runs' own streams, from their `build.log`. Jupiter's stream was first built
with a coarser survey of where its paths land in its boxes, and the rows marked "first build" and the quick light runs
below use that first build. The study now surveys the boxes more widely, and on circles that brings Jupiter's paths held
back from within 1.1 × 10⁻⁵ m/s to within 2 × 10⁻⁶ m/s. The Sun's stream on the ellipse is the full run's own, built
again by `sun_ellipse.py` to the same figures.*

- Hamilton–Jacobi is kept to 2 × 10⁻¹⁸ of $c^2$ by Jupiter's fit, and to 9 × 10⁻¹⁷ by the Sun's.
- The Sun's stream on circles misses its paths held back by up to 4 × 10⁻⁵ m/s. Along the light it is within
  2.5 × 10⁻⁵ m/s of `StripAction`'s, and 99% of the points are within 4 × 10⁻⁶ m/s. The worst point is at the edge of
  its box nearest Jupiter, 0.085 AU from it, where no carrier uses the Sun's stream.
- Jupiter's fit round it and its boxes agree within 1.4 × 10⁻⁶ m/s where both reach on circles, and within
  2 × 10⁻⁷ m/s on the ellipse.
- On the ellipse the new paths arrive at Jupiter, or at the Sun, at any moment, so most of them pass the light between
  the three moments fitted. The fits follow them as well there as at the moments fitted. So taking each fit between
  the moments by the quadratic through all three adds nothing that these checks can see.
- The worst misses round Jupiter, up to 6 × 10⁻⁵ m/s, are all at the fit's inner edge, 30,000 km from Jupiter's
  centre. That is inside the planet, and the nearest ray passes at 71,500 km. One new path of 88 in Jupiter's box
  beyond it was off by 2.4 × 10⁻⁴ m/s. A second draw at the same moment put 278 paths in that box, all within
  3 × 10⁻⁶ m/s, so that one path is not yet explained.
- The Sun's stream's worst misses, up to 2 × 10⁻⁴ m/s in one check and 4 × 10⁻⁵ m/s in another, are at the inner
  edge of its box beyond Jupiter, 0.08 AU from it, on paths that pass 0.032 to 0.038 AU from Jupiter, which turns
  them. Beyond 0.1 AU of Jupiter, where the Sun's stream carries the light in every carrier, 635 new paths are all
  within 5 × 10⁻⁶ m/s. The same check on circles, of the full run's stream, finds the same: 638 new paths beyond
  0.1 AU within 1.6 × 10⁻⁶ m/s, and the worst, 2 × 10⁻⁵ m/s, at the same edge.
- Most of the difference from the table along the light is the table's. Paths followed one at a time differ from the
  table by 1 × 10⁻⁵ to 7 × 10⁻⁵ m/s at 0.46 AU from Jupiter, and by under 5 × 10⁻⁶ m/s within 0.16 AU of it.
- The Sun's stream first missed `StripAction`'s flow by up to 275 m/s, at the corners of stage 2's boxes, where none
  of its paths had landed. The boxes now reach 0.64 AU either side of Jupiter, and the survey that finds where the
  paths land is finer. Each fit reports how well its paths cover its box: no point of the Sun's boxes is more than
  0.007 AU from a path, and no point of Jupiter's more than 0.011 AU.

**Light past Jupiter, carried by Jupiter's stream all the way.** These are quick runs, one carrier only, before the
full runs. Each angle is the model's less general relativity's, in µas, at the steps 0.002, 0.001 and 0.0005, and then
with no step.

| Orbit and form | At 1 $R_J$ | At 10 $R_J$ |
| --- | --- | --- |
| Circles, exact form, stage 4 | +3.923, +1.005, +0.248; −0.005 | +2.915, +0.723, +0.207; +0.035 |
| Circles, exact form, stage 2 | +3.640, +1.188, +0.196; −0.134 | +3.727, +0.666, +0.346; +0.239 |
| Circles, flow form, stage 4 | +4.709, +1.796, +1.038; +0.785 | +2.988, +0.803, +0.288; +0.116 |
| Circles, flow form, stage 2 | +4.651, +1.727, +0.972; +0.720 | +3.071, +0.876, +0.363; +0.192 |
| Ellipse, exact form, stage 4 | +4.222, +0.982, +0.236; −0.013 | +3.152, +0.693, +0.174; +0.001 |
| Ellipse, flow form, stage 4 | +5.183, +1.958, +1.178; +0.918 | +3.248, +0.792, +0.276; +0.103 |

- **In the exact form, stage 4's angles fall as the square of the step,** or a little faster, each halving dividing
  them by 3.8 to 4.7. With no step they are within 0.04 µas of general relativity's on circles, and within 0.013 µas
  on the ellipse. Stage 2's did not: the second halving divided them
  by 2.5 at 1 $R_J$ and by 9.6 at 10 $R_J$, and with no step they were −0.13 and +0.24 µas.
- **The difference is the engine's flow round Jupiter.** Within 3 × 10⁹ m of Jupiter, stage 2's exact form took its
  flow from `engine/turning.py`'s `LocalTurningFlow`, which keeps Jacobi's constant at +76 m²/s², not 0. That flow is
  1.2 to 3.1 mm/s faster than the stream, and it jumps by that much at 3 × 10⁹ m, where `FreeFallTurning` changes to the
  table, so the light crosses a jump on its way in and again on its way out. Stage 4's stream is one flow inside and
  out. In the flow form, which never used `LocalTurningFlow`, the two stages agree to within 0.08 µas at every step.
  What is left there is the difference between the table's flow and the stream's.
- **On the ellipse, a stream that changes with time carries the light as well as on circles.** In the exact form it
  comes within 0.013 µas of general relativity's with no step. Stage 3's carried flow, corrected and crossed by one
  clock, was about 0.6 µas off at 1 $R_J$ and 0.55 µas at 10 $R_J$ with no step, on the same ellipse. That case crosses its seam 0.5 AU from Jupiter on
  the way in and again on the way out, and this one crosses nothing. In the flow form, model 3.2 on the ellipse is
  0.13 µas further from general relativity than on circles at 1 $R_J$, and 0.01 µas nearer at 10 $R_J$.
- **Why `LocalTurningFlow` is off.** A separate session has since found the cause. The flow's paths start 1 km from
  Jupiter's centre and are followed outward in steps of the log of the distance. The flow kept that log as a running
  total, adding the same step each time. Near the paths' start each addition rounds the same way, so the total runs
  slowly ahead of the paths, and each path gains a little energy. Adding up that rounding alone, with no physics,
  gives +75.7 m²/s² from 1 km, −1.3 m²/s² from 100 km and +0.03 m²/s² from 1,000 km, which are the offsets measured
  here. So the offset does depend on the step. Halving the step left it at +75.6 to +75.9 m²/s² only by chance, and a
  step of 0.001 would give +0.96 m²/s². Its own check, `worst`, does report it, as 2.6 × 10⁻⁷ of $|\mathbf w|^2$.
  That session's mend works out the log at each step from the last node, and starts the paths at 100 km. Jacobi's
  constant is then within 0.005 m²/s² of 0. The mend is on the branch `claude/xenodochial-wu-ffbd14`, not on this
  one, and other studies use this flow too, so it needs its own check of the runs it would move.

**Light, whichever stream carries it.** The full runs trace all eight carriers, in both forms and at the three steps,
on both orbits. The runs are `logs/streamsEccentric/streamsEccentric_2026-12-15_19-57-02/` on the ellipse and
`…_19-57-05/` on circles, and their rays reach the observer to within 1 cm. Each angle is the model's less general
relativity's, in µas, measured with one observer and extrapolated to no step from the two finest steps. Each cell
gives it at 1 and at 10 Jupiter radii. Stage 2's, on circles, are beside them, without one potential's seam
(`stage4-checks/compare_runs.py`).

The exact form:

| Carrier | Ellipse | Circles | Stage 2, circles |
| --- | --- | --- | --- |
| Jupiter's stream all the way | −0.013, +0.001 | −0.008, +0.035 | −0.134, +0.239 |
| The Sun's stream beyond 0.5 AU of Jupiter | −0.009, +0.024 | −0.007, +0.010 | −0.018, +0.085 |
| The Sun's stream beyond 0.3 AU | −0.014, +0.007 | −0.011, +0.001 | −0.063, +0.132 |
| The Sun's stream beyond 0.2 AU | −0.007, +0.001 | −0.028, +0.023 | −0.095, +0.133 |
| The Sun's stream beyond 0.1 AU | −0.026, +0.022 | −0.033, +0.005 | −0.097, +0.127 |
| The Sun's stream before a line 0.3 AU short of Jupiter | −0.014, +0.029 | −0.014, +0.048 | −0.119, +0.250 |
| The same line at 45° | −0.048, +0.021 | −0.003, +0.043 | −0.131, +0.244 |
| The Sun's stream after a line 0.3 AU past Jupiter | +0.006, −0.006 | −0.017, −0.003 | −0.082, +0.113 |
| How far apart the carriers are | 0.054, 0.035 | 0.030, 0.051 | 0.116, 0.165 |

The flow form:

| Carrier | Ellipse | Circles | Stage 2, circles |
| --- | --- | --- | --- |
| Jupiter's stream all the way | +0.931, +0.103 | +0.785, +0.116 | +0.720, +0.192 |
| The Sun's stream beyond 0.5 AU of Jupiter | +0.953, +0.101 | +0.784, +0.108 | +0.830, +0.062 |
| The Sun's stream beyond 0.3 AU | +0.969, +0.123 | +0.775, +0.091 | +0.810, +0.087 |
| The Sun's stream beyond 0.2 AU | +0.987, +0.119 | +0.779, +0.100 | +0.787, +0.103 |
| The Sun's stream beyond 0.1 AU | +0.993, +0.150 | +0.793, +0.103 | +0.804, +0.104 |
| The Sun's stream before a line 0.3 AU short of Jupiter | +0.938, +0.120 | +0.800, +0.134 | +0.746, +0.218 |
| The same line at 45° | +0.932, +0.110 | +0.774, +0.105 | +0.726, +0.181 |
| The Sun's stream after a line 0.3 AU past Jupiter | +0.946, +0.106 | +0.763, +0.080 | +0.785, +0.066 |
| How far apart the carriers are | 0.062, 0.049 | 0.037, 0.054 | 0.110, 0.156 |

- **Where the light changes stream matters less than in stage 2.** On both orbits and in both forms, every carrier
  agrees with every other to within 0.062 µas, where stage 2's agreed to within 0.17 µas. No carrier is more than
  0.04 µas from the light that Jupiter's stream carries all the way, except on the ellipse in the flow form. There
  the Sun's stream beyond 0.2 AU and beyond 0.1 AU are 0.056 and 0.062 µas from it at 1 Jupiter radius, and the Sun's
  stream beyond 0.1 AU is 0.047 µas from it at 10.
- **How far that has settled.** Each halving of the step divides the change in the angles by 3 to 5.5, as it should
  for the midpoint rule, which is of second order. The one exception is the Sun's stream beyond 0.1 AU on the ellipse,
  at 10 Jupiter radii. Its angles are small at every step, and the second halving divides their change by only 2.1 in
  the exact form and 2.8 in the flow form. Extrapolated instead from the two coarser steps, the carriers' differences
  from the light that Jupiter's stream carries all the way move by at most 0.07 µas on circles, as stage 2's moved by
  0.06 µas, and by at most 0.12 µas on the ellipse. From the coarser steps the carriers agree to within 0.07 µas on
  circles and 0.16 µas on the ellipse. So on circles the closer agreement holds whichever pair of steps is used, and
  on the ellipse it rests on the finest pair.
- **In the exact form every carrier is within 0.05 µas of general relativity.** Extrapolated from the two coarser
  steps instead, every carrier is within 0.04 µas of it on circles and 0.13 µas on the ellipse. Stage 2's exact form
  moved by up to 0.6 µas between the two, which the quick runs above put down to `LocalTurningFlow`.
- **On circles, the light that ends in the Sun's stream no longer stands apart.** In stage 2 it came out 0.04 to
  0.12 µas above the light that Jupiter's stream carries all the way at 1 Jupiter radius, and 0.09 to 0.15 µas below
  it at 10, in both forms. In stage 4 it is within 0.025 µas of that light at 1 Jupiter radius, and 0.008 to
  0.037 µas below it at 10. At 10 Jupiter radii the change, about 0.1 µas, is three times as much as the differences
  move with the pair of steps used, so it is real. At 1 Jupiter radius the change is about as much as they move, so
  there it is less certain.
- **So stage 2's 0.11 µas most likely came from Jupiter's stream as stage 2 took it, and not from the rule.** Stage 4's
  Sun's stream is within 2.5 × 10⁻⁵ m/s of stage 2's along the light, and the rule, the steps and the measurement are
  stage 2's. What stage 4 changed is Jupiter's stream, which stage 2 took from the engine's table and, in the exact
  form, from `LocalTurningFlow` within 3 × 10⁹ m of Jupiter.
- **The flow form is model 3.2's own error.** On circles it is 0.76 to 0.80 µas off general relativity at 1 Jupiter
  radius and 0.08 to 0.13 µas at 10, as in stage 2. On the ellipse it is 0.14 to 0.21 µas further off at 1 Jupiter
  radius, and within 0.05 µas of the circles' figures at 10.
- **So stage 4 passes for light.** Its pass asks for the carrier rule to hold to the levels of stages 2 and 3, about
  0.2 µas and 0.6 µas. Whichever stream carries the light, and wherever it changes, the angle moves by at most
  0.062 µas, or by 0.16 µas from the two coarser steps. The other half of the pass, fringes that move with the bodies,
  is the waves' ("The waves", below).
- The runs took 89 minutes on the ellipse, on 5 processes, and 86 on circles, on 4, on a machine that another study
  was also using. Building the streams took 16 and 6 minutes of that.

**The waves.** The second half of stage 4 is `studies/streams_waves.py`. It gives each stream a density, writes each
stream as a wave and adds the two. It does so for the waves pages' bodies, not for the Sun and Jupiter: two of a solar
mass, and a solar mass with a tenth of one, 200,000 km apart. They are held still, put on circles round their centre
of mass, and put on an ellipse of eccentricity 0.5 whose semi-major axis is that distance.

- **Each stream is built as in the light run, with a density.** Its paths are stage 4's: one arrives at the body at
  each moment from each direction, with its clocks showing harmonic time, and each is followed back in time, as in
  `studies/streams_eccentric.py`. These are not quite option B's clocks, which start at rest far away. A clock that
  reaches a body moving at a steady speed showing harmonic time comes in from far away at the body's speed, relative
  to the body, so it is not at rest there. Each body takes in space evenly from every direction in its own frame, at a
  rate in proportion to its mass (rule T). A stream's density along a path is that intake divided by how far apart the
  neighbouring paths are, and that spacing is followed along each path with the path itself. At a place, the
  stream's $S$, density and flow are those of the path through it, which Newton's method finds, so nothing is
  interpolated.
- **The waves use each stream proper.** A path that has crossed its neighbours has been through a fold. The paths
  that have not make the stream proper, which is what the waves use. On the ellipse, at one moment, the lighter body's
  stream proper reaches the places round the darkest place twice. There a path that goes the long way round, with a
  twentieth of the density, crosses the direct ones without a fold, and the direct one is taken.
- **Held still, the streams are the waves pages' streams.** Each matches `studies/flow_superposition.py` to within
  3 parts in 10¹⁰ in $S$, 2 × 10⁻⁵ in density, or 1.7 × 10⁻⁴ for the lighter body's stream, and 0.9 m/s in flow.
  The densities are equal where the pulls cancel. For equal bodies that is the centre of mass. For the other pair the
  two places are within 6 km of each other, which is about as much as the lighter body's density differs from
  `flow_superposition.py`'s.
- **On circles the fringes stand still in the turning frame.** An eighth of a turn later, at the same places relative
  to the bodies, $S$ has moved by at most 100 m²/s and the density by 2 × 10⁻⁹. For equal bodies the darkest place is
  still the centre of mass. For the other pair the densities are equal 0.0124 D, about 2,500 km, nearer the lighter
  body than where the pulls cancel, and the fringes have moved with that place. $S_0 - S_1$ there is what it is at the
  darkest place of the bodies held still, to within a difference that would move the fringes by 7 km. The fringes
  lean 15 to 16 degrees from square to the line through the bodies.
- **On the ellipse the fringes come back after each orbit.** A whole orbit later everything is the same, to within
  37 m²/s in $S$ and 2 × 10⁻⁹ in density. For equal bodies the centre of mass is the darkest place at every moment,
  with $S_0 = S_1$ there, by symmetry. For the other pair the darkest place stays 0.008 to 0.014 D nearer the lighter
  body than where the pulls cancel, and the fringes lean 11 to 19 degrees.
- **At the darkest place the fringes sweep out and back.** For the second pair, $S_0 - S_1$ there goes from
  2.23 × 10¹⁴ m²/s at periastron to 3.86 × 10¹⁴ m²/s at apastron. At those two moments it is what it would be for the
  bodies held still at that distance apart, to within 0.03%, and that grows as the square root of the distance. So as
  the bodies go round, fringes cross the darkest place and come back. How many cross it in each half orbit is
  1.6 × 10¹⁴ m²/s divided by $2\pi\kappa$, which is left open. In between, $S_0 - S_1$ there differs from the
  held-still value by up to 4.5%, in proportion to how fast the bodies move apart or together, and with the opposite
  sign on the way in. Between 84% and 88% of that difference is the term each stream gains from its own body's motion
  along the line between them, $-\mathbf V_k\cdot(\mathbf x - \mathbf X_k)$.
- **The steps.** Halving the step moves $S$ by at most 16,000 m²/s, the density by 6 × 10⁻⁶ and the darkest place by
  17 m. The paths found miss their places by at most 4 mm, and the flows keep Hamilton and Jacobi's equation to within
  2 parts in 10⁹ of $\Phi$.
- **So the fringes move with the bodies, and stage 4 passes.** Its pass asks for fringes that move with the bodies,
  and for the carrier rule to hold to the levels of stages 2 and 3, which the light run showed.
- **The net flow of space.** The study also adds the two streams' currents, $\rho_0\mathbf u_0 + \rho_1\mathbf u_1$,
  which keeps the amount of space, and sets the sum against Newton's pull, scaled so that the two are the same for one
  body alone. It does so at places 0.25 D apart, out to 1.5 D from the centre of mass, with the bodies held still, on
  circles, and on the ellipse at periastron, a quarter orbit on and apastron. Held still, the sum of the streams proper
  points along the pull to within 3.2 degrees at half the places for equal bodies, and to within 1.2 degrees for the
  other pair. Within 1 D of the centre of mass it is 1% to 7% smaller for equal bodies, as Waves and Streams found.
- **As the bodies move, most of the difference is the space each body carries along.** As it is, the sum departs from
  the pull by 1.1 to 9.6 degrees at half the places. Each stream moves with its own body, so its current includes
  $\rho_k\mathbf V_k$. For one body alone, the current less that is exactly the pull, moving or not. For the two
  bodies, the sum less those two currents is within 0.65 to 2.1 degrees of the pull at half the places, no further
  from it than with the bodies held still. Within 1 D of the centre of mass it is within 10% of the pull's size,
  except at periastron, where it is up to 32% smaller for equal bodies and 15% smaller for the other pair.
- **A few places depart much further.** For the second pair, they are where the two pulls nearly cancel. Next to where
  they cancel at apastron, the pull is 1% of the two bodies' pulls added, and the sum is 14 times the scaled pull. For
  equal bodies at periastron, when the bodies are closest and fastest, places in two opposite quarters, 1.3 to 2.3 D
  from the bodies, depart by 20 to 72 degrees, even less the carried current. The study does not show why.
- **The swirl stays.** The sum has a little swirl, moving or not. At half the places its curl is 1% to 13% of the
  size of its gradient, with the bodies held still or less the carried current. So it is not a free-fall flow, and
  it still cannot be the carrier.
- **The folded sheets carry space too.** With the bodies held still, they are found wherever the streams proper are,
  and adding them brings the sum nearer the pull. For equal bodies it is then within 2.7 degrees of the pull within
  1 D of the centre of mass, and between 6% smaller and 2% larger. As the bodies move, the grid of paths resolves the
  folded sheets at none to three quarters of the places, so the sum over every sheet is given only there.
- The runs took an hour and three quarters on 8 processes of a machine that another study was also using: 9 minutes
  for the check with the bodies held still, 12 for the circles, 41 for the ellipses and 34 for the net flow.

**What it did not do.**

- **The waves behind each body.** The waves use each stream proper. Behind each body, where the other body's stream
  is focused and folds, the waves are not given, and no Bessel wave is put there, as the waves pages do for bodies at
  rest.
- **The $1/c^2$ part of harmonic time.** The streams are at Newton's order, where every clock here shows the same
  time. Counting both waves on harmonic time, which differs from each stream's own time at order $1/c^2$, is not
  built.
- **The Sun and Jupiter.** The waves are built for the waves pages' bodies, 200,000 km apart, and not for the light
  run's Sun and Jupiter.
- **$\kappa$.** Where the fringes lie is given as lengths that do not depend on $\kappa$. How far apart they are,
  $2\pi\kappa/|\mathbf u_0 - \mathbf u_1|$, is left open, as on the waves pages.
- **The fold behind Jupiter.** The Sun's paths that pass within 0.03 AU of Jupiter are left out of its fit, because
  Jupiter turns them across the others, as in stage 2. So the Sun's stream is not fitted behind Jupiter, where it
  folds, and no carrier asks for it there.
- **The $\chi$ tables.** As in stage 2, the exact form stands in for a perfect $\chi$ table, and none was built.

**What comes next.** Stage 4 is done in both halves, and three smaller things are left. A fourth step, 0.00025, on the
ellipse would say whether the light's carriers there agree to within 0.06 µas, as the finest pair of steps says, or
only to within 0.16 µas, as the coarser pair says. With the streams reused, it would take about 40 minutes on eight
free cores. The waves could be given behind each body, where each stream folds, with the waves pages' Bessel wave.
And they could be counted on harmonic time to order $1/c^2$, which is where the one clock that The Waves and Harmonic
Time found would first show.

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
     The page had put the 42 m down, most likely, to the correction's grid. The wave picture offered a second reading
     for stage 1 to test: the light body's stream there is near its fold. Stage 1 finds it is the grid, and the page
     now says so. With the step's error taken out, that light is 47 m off with the grid, and 3 cm off with general
     relativity written exactly in the light body's flow's time.
8. **The published figures that both must keep:**
   - the fast mass, 94 m with model 2.3 against 9.0 km with model 2.2;
   - the Moon's de Sitter turn, $k = -0.009$, with 2.7 cm left over 90 days;
   - light past moving Jupiter, 1.0 and 0.4 µas from general relativity at the pages' step, and about 0.7 and
     0.15 µas with the step's error taken out (One Potential). The pages said 0.4 and 0.1 until stage 2 found that
     the study measured the model's two rays with the flow at two moments.

## The later stages

| Stage | What it builds | A pass looks like | Effort |
| --- | --- | --- | --- |
| 0 | The field law the waves need (`studies/streams_pair.py`) | L, T alone passes | done, in about 70 seconds |
| 1 | The carrier at rest. Each stream with its own $\chi_k$ table, from `studies/seam_unit_lapse.py`, over the whole plane. Light and the fast mass carried in stream 1 alone, in stream 2 alone, and with switches by the rule on surfaces that are not seams: planes at several angles, and spheres round each body. A ray straight down each stream's tail. The fold regions mapped from each wave's $q$. | Every choice within 1.8 m for two equal bodies. For ten to one, switching to the heavy body's stream behind it brings 42 m down towards 4.6 to 11 m, or else it doesn't, and the grid is the cause. | done, and it passed ("Stage 1" above). The run takes about 55 minutes on six cores, with the tables already built, and the check with no grid about 50 minutes |
| 2 | Moving streams on circles. Each branch of the turning flow as a stream, with its own $\chi$ table from the branch's lapse. Light past moving Jupiter, in each usable branch and with switches by the rule. | Within One Potential's 0.4 and 0.1 µas, whichever branch carries the light | done, without the $\chi$ tables, and it passed all but 0.11 µas ("Stage 2" above). The run takes about 40 minutes on 8 cores |
| 3 | The common clock across the carried flow's seam, off circles. A new crossing in `engine/metric.py`'s `crossSeam`, as an option, keeping the published runs as they are: the time shifted by the jump, the energy changed by the jump's rate, and the momentum changed along the jump's whole gradient. Then `studies/eccentric_light.py` at the pages' 0.6 AU, where the rays cross the seam 0.5 AU from Jupiter. Then the white body beside a black one, moving, which the seams interlude has not run. | 200,000 µas falls to under 1 µas, as for rays that stay in Jupiter's region (stage 1 of the earlier sessions: under 1 µas at $e = 0.5$) | done, and it passed ("Stage 3" above). The two studies take about 40 and 10 minutes on 8 cores |
| 4 | Streams off circles in their own right. $S_k$ that changes with time, from rays out of rest far away; densities from continuity; the waves added on harmonic time; the carrier rule on eccentric orbits. | The fringes move with the bodies, and the carrier rule holds to the levels of stages 2 and 3 | done, and it passed ("Stage 4" above): the streams built, the light run with all eight carriers on both orbits, and the densities and the waves. Each light run took about an hour and a half on 4 or 5 cores of a busy machine, of which building the streams took 6 minutes on circles and 16 on the ellipse. The waves and the net flow took an hour and three quarters on 8 cores of a busy machine |

**How likely each is to pass.** These are judgements, not results, except for stages 1 to 4, which have been run.

- **Stage 1: run, and it passed.** It had been judged about four in five. With each stream written exactly in its
  own time, the rule is an exact change of coordinates. Light and a fast mass then come within 0.4 m and 0.9 m of
  general relativity's paths, whichever of the twelve carriers takes them, and a third step shows that most of that
  is the step's. With the flow model's streams, what is left is the grid of $\chi$.
- **Stage 2: run, without the $\chi$ tables, and it passed all but 0.11 µas.** It had been judged about two in
  three, if each branch's $\chi$ table could be built where its branch is usable. The tables were not built. The
  exact form stands in for perfect ones, and the flow form is model 3.2 as it stands. Whichever branch carries the
  light, the angle moves by at most 0.17 µas. Stage 1 found that the grid of $\chi$ is what limits the streams, so
  the tables, when they are built, will need checking against $\chi$ worked out directly.
- **Stage 3: run, and it passed.** It had been judged about three in four, and the most useful stage. Each region of
  the corrected carried flow is general relativity's metric written in that region's time, so the covector rule is
  an exact change of coordinates, and the 200,000 µas went.
- **Stage 4: run, and it passed.** It had been judged about even, with rays and folds that change with time the
  hardest numerical work here. The rays that change with time are built. Each stream is worked out from its own
  body's path, and wherever it carries the light it follows paths it was not fitted to within 10⁻⁵ m/s, on circles and
  on the ellipse. Whichever stream carries the light, and wherever it changes, the angle moves by at most 0.062 µas on
  either orbit, where stage 2's moved by 0.17 µas. With the densities, the fringes stand still in the turning frame on
  circles and come back after each orbit on the ellipse, so they move with the bodies. The streams' folds are found,
  but the waves leave them out.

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
- **Stage 1 has passed too.** At rest, either stream can carry a thing, and the thing can change stream on any of
  the lines and circles tried. Nothing chooses between the streams but how well each one's correction is known. In
  the flow model's form that is the grid of $\chi$, and it matters far more for a fast mass than for light. Seams:
  Where had said its 42 m was most likely the correction's grid. Stage 1 shows that it is, and at the user's word
  the page now says so, with the study in its footnote and on the Models page.
- **Stage 2 has passed too, without the $\chi$ tables.** For bodies on circles, either branch of the turning flow can
  carry light past Jupiter, and the light can change branch on any of the circles and lines tried. The angle moves by
  at most 0.17 µas. Near the light, all that limits a branch is how far it reaches: the Sun's branch does not reach
  Jupiter itself.
- **One Potential's light figures have been corrected.** `light_two_rays.py` measured the model's two rays with the flow
  at two moments. At the user's word it now has one observer measure both, and so does `eccentric_light.py`, through it.
  One Potential's light is 1.0 and 0.4 µas off general relativity at the pages' step, where the pages said 0.4 and 0.1,
  and it still passes, by far, against the radio telescopes' 10 µas. The turning flow's figures moved by about 0.1 µas,
  and the corrected carried flow's on One Time or Many by 0.02 µas. Seven pages now give the new figures ("The
  measurement corrected", in stage 2).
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
- Stage 1:
  - `studies/streams_carrier.py`: the carrier at rest, with the setting `STREAMS_FORM=exact` for the check with no
    grid. Its $\chi$ tables are `seam_unit_lapse.py`'s (`UNIT_CACHE`);
  - its runs: `logs/streamsCarrier/streamsCarrier_2026-12-14_18-42-42/`, and
    `logs/streamsCarrier/streamsCarrier_2026-12-14_20-21-35/` with no grid;
  - the checks on those runs, among them the third step, are scratch scripts in
    `notes/review/scratch/moving-streams/stage1-checks/`, with a README. The paths they saved, in `.npz` files, are
    not kept in the repository.
- Stage 2:
  - `studies/streams_turning.py`: moving streams on circles. Its `StripAction` fits the Sun's stream round the light
    to the Sun's own paths. The setting `STREAMS_FLOWS=table` runs the first version, with the table's flows, and
    `STREAMS_FLOWS=bicubic` the second, with `SmoothAction`'s fit to each table;
  - its run: `logs/streamsTurning/streamsTurning_2026-12-15_09-43-21/`. The run before it,
    `logs/streamsTurning/streamsTurning_2026-12-15_08-47-51/`, traced the same rays but measured them as
    `light_two_rays.py` did. The second version's run, `logs/streamsTurning/streamsTurning_2026-12-15_07-48-42/`,
    was stopped when its angles did not settle as the step was halved, and is incomplete;
  - the checks are scratch scripts in `notes/review/scratch/moving-streams/stage2-checks/`, with a README.
    Among them are the quick look with the first version, the circulation round squares near Jupiter, the second
    version's jumps and the fit's own checks. Others are the measurement with one observer, in this study and in
    `light_two_rays.py` and `eccentric_light.py`.
- Stage 4:
  - `studies/streams_eccentric.py`: streams off circles, each worked out from its own body's path and fitted round the
    light. The setting `STREAMS4_ORBIT=circle` puts the bodies on stage 2's circles, and `STREAMS4_FITS` reuses the
    streams an earlier run built;
  - its runs: `logs/streamsEccentric/streamsEccentric_2026-12-15_19-57-02/` on the ellipse and
    `logs/streamsEccentric/streamsEccentric_2026-12-15_19-57-05/` on circles;
  - the checks are scratch scripts in `notes/review/scratch/moving-streams/stage4-checks/`, with a README, among them
    the quick light runs with Jupiter's stream carrying the light, and `compare_runs.py`, which sets the full runs'
    carriers beside stage 2's. The streams they saved, in `.npz` files, are not kept in the repository;
  - `engine/turning.py` is unchanged. Its `LocalTurningFlow` keeps Jacobi's constant at +76 m²/s² round Jupiter
    ("Stage 4" above, which gives the cause and a mend on another branch);
  - `studies/streams_waves.py`: the densities, the waves and the net flow of space, for the waves pages' bodies;
  - its runs: `logs/streamsWaves/streamsWaves_2026-12-15_23-07-59/` (the check, the circles and the ellipses; at one
    moment on the ellipse for masses 1 and 0.1 it left the darkest place blank),
    `logs/streamsWaves/streamsWaves_2026-12-16_00-18-28/` (that ellipse again, with the most direct path taken where a
    stream proper reaches a place twice) and `logs/streamsWaves/streamsWaves_2026-12-16_00-52-57/` (the net flow);
  - their printed output is in `notes/review/scratch/moving-streams/stage4-waves/`, with a README, and so is
    `darkest_place.py`, which finds how much of $S_0 - S_1$'s difference at the darkest place, from its value for the
    bodies held still, is each stream's term from its body's motion.
- The measurement corrected:
  - `studies/light_two_rays.py`: `measured` has one observer measure both rays, and the summary gives the step, the
    integrator and three decimals. `studies/eccentric_light.py` and `studies/streams_turning.py` say so in their notes;
  - the runs: `logs/modelChecks/lightTwoRays_2026-12-15_17-02-15/` (the pages' run), `…_16-29-41/` (the same rays,
    printed to two decimals), `…_16-15-59/` (the step 0.001), `…_16-56-39/` (general relativity in one potential's time,
    with rays 2 AU long) and `logs/modelChecks/eccentricLight_2026-12-15_16-15-59/` (the one-clock cases);
  - `notes/stage1-unrun-cases.md`: its light at 0.3 AU, estimated with one observer;
  - the pages: One Potential, One Time or Many, Part 3's Conclusion, Carrying the Flow, The Turning Flow, The Turning
    Flow, Curved, and the Conclusion;
  - the runs' printed output, and `grt.py`, which ran the 2 AU run, are in
    `notes/review/scratch/moving-streams/observer-fix/`, with a README.
