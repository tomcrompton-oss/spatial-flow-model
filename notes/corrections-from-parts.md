# The corrections of models 2.3 and 3.3, built from the model's own parts: a design note

December 2026. A working note, not a website page. It follows the "Term by term" section that PR #67 adds to
What Comes From Outside, and that PR's check D in `studies/field_from_bodies.py`. What Is Still Open lists one item
under "What is put in, not derived": the small corrections of models 2.3 and 3.3 were taken from general relativity's
metric to the first order beyond Newton. An argument says they follow from the flow, but no study derives them. This
note asks whether they can be built from the model's own four sources instead. It then plans a study that builds them
and compares each with the correction the models use now. The study's results are recorded at the end.

## The corrections

### Model 2.3: bodies at rest

The code is `engine/corrected.py`. General relativity's metric for bodies at rest, to the first order beyond Newton,
is $-A\,c^2dt^2 + B\,\delta_{ij}dx^idx^j$, with
$$A = 1 - \frac{2\Phi}{c^2} + \frac{2\Phi^2 - 2\psi}{c^4},\qquad B = 1 + \frac{2\Phi}{c^2},\qquad
\psi = -\sum_k\frac{GM_k}{d_k}\sum_{j\ne k}\frac{GM_j}{d_{kj}}.$$
In the time $T = t + W/c^2$, clocks moving with space keep $T$ exactly when $|\nabla W|^2 = c^2B(1 - A)/A$. With
$W = S + \chi/c^2$, where $S$ is the potential flow's own function, the correction $\chi$ obeys
$$\mathbf u\cdot\nabla\chi = -q,\qquad q = 3\Phi^2 + \psi,$$
along the potential flow $\mathbf u = -\nabla S$. It is built up along each flow line, counted from the body. Round a
lone body it is $-3\sqrt2\,(GM)^{3/2}/\sqrt r$, kept as a formula, and the rest is kept on grids round each body.

The source $q$ has three parts:

| Part of $q$ | What it is |
| --- | --- |
| $3\sum_b\Phi_b^2$ | each body's own; for one body alone it is the whole of $q$ |
| $6\sum_{a<b}\Phi_a\Phi_b$ | the products of different bodies' potentials |
| $\psi$ | the binding: each body's potential times the others' potential at it, with a minus |

In the code, $q$ is typed in from general relativity's metric: `trace` in `engine/corrected.py` integrates
`3*Up*Up + cross(p)`.

### Model 3.3: two bodies on circles

The code is `engine/carried.py`'s `FreeFallTurning(bodies, lapse=False, chi=1, jacobi=0.0)`. It is general relativity's
first post-Newtonian metric in harmonic coordinates (`engine/metric.py`'s `PostNewtonian`, with its potentials $U$,
$U_j$ and $\psi$) written in the time of the turning flow with Jacobi's constant 0, $t = T + \phi/c^2$, where
$\mathbf u_0 = \nabla\phi$ and $\phi_T = U - |\mathbf u_0|^2/2$ (Bernoulli). In the 3+1 form
$$\gamma = \delta + \frac{2U\delta - \mathbf u_0\mathbf u_0}{c^2},\qquad
\gamma\mathbf u = \mathbf u_0\Big(1 + \frac{\phi_T - 2U}{c^2}\Big) + \frac{4\mathbf U_j}{c^2},$$
$$N^2 - 1 = \frac{1}{c^2}\Big[(\mathbf u\cdot\gamma\mathbf u - |\mathbf u_0|^2)
+ \frac{\phi_T^2 - 4U\phi_T - 2\psi + 2U^2}{c^2}\Big]$$
(less a term for the time offset between $T$ and the harmonic time at the point). One Potential lists three
corrections:

1. **The flow slowed slightly**: $\mathbf u_0(\phi_T - 2U)/c^2$ in $\gamma\mathbf u$. For one body at rest, with $\chi$'s
   own part, it is $u^2 = 2\Phi(1 - \Phi/c^2)$.
2. **The moving potentials**: $4\mathbf U_j/c^2$ in $\gamma\mathbf u$.
3. **The correction $\chi$** that keeps clocks slowed only by their speed. It carries the lapse's first
   post-Newtonian part, $Q = c^4(N^2 - 1)/2$, into the flow: $D\chi/DT = Q$, kept round the Earth on a table
   (`ChiTable`). For bodies at rest it is model 2.3's.

The space $\gamma$ is model 3.2's, but it comes from the same metric. In the code all of this is typed in from general
relativity's metric: `FreeFallPN.parts3` takes $U$, $\mathbf U_j$ and $\psi$ from `PostNewtonian.terms`, and its 3+1
form assumes the metric's $-2U^2$, $-4\mathbf U_j$ and $(1 + 2U)\delta$.

## The four sources

From the Term by term section:

- **The flow.** It is one body's field, exactly.
- **Special relativity.** It gives that field for a body that moves.
- **The clocks and rulers of another body's field.** Near a body, its own field is the field it would have alone,
  measured with the clocks and rulers of the place where it is. This is the equivalence principle.
- **The ball law.** It says how the fields of separate bodies combine in the space between them, and how a body's
  pull spreads out from it. It is Einstein's equation, put in from outside.

## Which source should give each piece

| Piece of the metric | Used by | Source |
| --- | --- | --- |
| $U$ in the clocks and in space | every correction; 3.3's first | the flow, with Newton's sum of the bodies' potentials, which the potential flow already has |
| each body's own $-2U_b^2$ in the clocks | 2.3's $3\sum\Phi_b^2$; 3.3's $Q$ | the flow: one body's field, exactly |
| the moving potentials, $g_{0i} = -4U_i$ | 3.3's second; its $Q$, through $\mathbf u\cdot\gamma\mathbf u$ | special relativity: a body's field at rest, boosted |
| $\psi$'s kinetic part, $\tfrac32v^2$, and the part of $\tfrac12\partial_t^2\sum mr$ that depends on velocities | 3.3's $Q$ | special relativity: the same boost |
| $\psi$'s binding part, $-U_{\rm others}$ at the body | 2.3's $\psi$; 3.3's $Q$ | the others' rulers, with the ball law's share |
| the products of different bodies' potentials in $-2U^2$ | 2.3's products; 3.3's $Q$ | the ball law: clock rates multiply |
| $2U$ in space with more than one body | 2.3, through $B$; 3.3's space and $Q$ | the ball law: spaces add, at this order |
| the part of $\tfrac12\partial_t^2\sum mr$ that depends on accelerations | 3.3's $Q$ | the ball law: a body's pull spreads at the speed of light |

Two notes on the table.

- **The products in model 2.3's source come from three places.** Written as $q = \tfrac12c^2[c^2(1 - A)/A - 2\Phi
  - \mathbf u\cdot k\,\mathbf u]$, with $k = \gamma^{-1} - \delta$, the $6\Phi_a\Phi_b$ is $2\times$ (the Newtonian
  clock rate of the summed potential, $1/A$) $+\,2\times$ (the summed space) $-\,1\times$ (the ball law's products
  in the clocks), each times $2\Phi_a\Phi_b$. So two of its three parts are the sum of Newtonian fields, and one is
  the ball law's own nonlinearity.
- **The binding needs two sources.** Near body 2, its field in body 1's clocks and rulers gives the term in both
  masses as −6 in $g_{00}$ (check B). The ball law's rule that clock rates multiply supplies −4 of it everywhere
  (check C), and stretching body 2's own distances by body 1's rulers supplies the other −2, which is the binding.

## What deriving means here

Built from the parts, not copied from the metric. The study never evaluates `PostNewtonian`, the source
$3\Phi^2 + \psi$, or the formulas for $\psi$, $\mathbf U_j$ or $-2U^2$. It builds the metric, at any point and time,
in harmonic coordinates, from four operations, one for each source.

1. **The flow round one body.** Space falls at $u = \sqrt{2GM/r}$, and a clock held still is slowed by its speed
   through space, so in the static time $-g_{00} = 1 - u^2/c^2$, and the static space has $\gamma_{rr} =
   1/(1 - u^2/c^2)$. This is the change from the flow's own time to the static time, and it is exact: round one body
   the flow is Schwarzschild's spacetime. The radius is then relabelled $R = r - GM/c^2$, which puts the field in
   harmonic coordinates. That is a choice of coordinates, made because the models' corrections are written in them.
2. **Special relativity.** A moving body's field is its field at rest, Lorentz-boosted to its velocity. The boost is
   done numerically, on the 4 × 4 metric.
3. **The others' rulers.** Each body's own field is measured with the rulers of the other bodies' space where it
   is: its distances are stretched by $\sqrt{1 + \tfrac13\,{\rm tr}\,h}$, with $h$ the other bodies' own space at
   the body, as the build gives it.
4. **The ball law**, in three rules at this order:
   - clock rates multiply: $\ln(-g_{00})$ is the sum of each body's own;
   - the shifts and the spaces add;
   - each body's field is taken from where it was, and how fast it was moving, when its pull left it at the speed
     of light, carried on in a straight line to the present. This is Liénard and Wiechert's construction.

Then come the model's own operations, which are the premise and not taken from anywhere:

- **Model 2.3: the clock condition.** In the time $T = t + W/c^2$, clocks moving with space keep $T$ when
  $\nabla W\cdot\gamma^{-1}\nabla W = c^2(1 - A)/A$, so
  $q = \tfrac12c^2\left[c^2(1 - A)/A - \mathbf u\cdot\gamma^{-1}\mathbf u\right]$, which is
  $\tfrac12c^2\left[c^2(1 - A)/A - 2\Phi - \mathbf u\cdot k\,\mathbf u\right]$ because $|\mathbf u|^2 = 2\Phi$, with
  $A$ and $\gamma$ the built ones and $\mathbf u$ the model's potential flow. The correction is then integrated along
  the flow lines exactly as the model integrates it.
- **Model 3.3: the change of time.** The built metric is taken to the time $t = T + \phi/c^2$ exactly, as
  `engine/metric.py`'s `SlicedPN` does, and its 3+1 parts are read off. The lapse's first post-Newtonian part is then
  carried along the flow by the model's own `ChiTable`.

**Taking the first post-Newtonian part.** The built metric has every order in it, but each model's correction is the
first post-Newtonian part of what the model asks for. For model 3.3 the higher orders are far too small to matter
round the Sun and the Earth, and the study uses the build as it is. For model 2.3 they are not. The model follows
each flow line in to 2 km from a Sun, so that the correction can be counted from the body, and there $GM/rc^2$ is
0.74: the higher orders are as large as the first. So the study works the built $q$ out with the speed of light
changed, by a factor $S$ chosen at each point to bring $U/c^2$ to $10^{-4}$, and at $2S$ and $4S$, and extrapolates to
an infinite speed of light (Richardson's extrapolation). That keeps the first post-Newtonian part and nothing else.
$S$ is large near a Sun and small far from the bodies, because $q$ is the small difference of two large numbers, and
rounds badly when $U/c^2$ is very small.

A first try used fixed factors of 4, 8 and 16. It left a remainder of the higher orders near each Sun that added an
almost constant $7\times10^{22}$ to every flow line's $\chi$, which is a few parts in a thousand of $\chi$ far out, and
it changed slightly from line to line with where the last step stopped. Choosing the factor point by point removes it:
the built $\chi$ is then the model's along each line to between a part in $10^{10}$ and a part in $10^8$.

**Why the rules are the ball law's.**

- For bodies at rest, the ball law in empty space for observers at rest is $\Delta_\gamma N = 0$. With
  $\gamma = (1 + 2U)\delta$, the equation to this order says that $\ln N$ is harmonic. So $N = e^{-U}(1 + h)$ with
  $h$ harmonic, and clock rates multiply. The harmonic part, $\sum c_b/r_b$, is what the ball law leaves free, and
  the rulers fix it. Check C checks this exactly.
- At the linear order the ball law is a wave equation. Its solution for a point mass is the delayed field, and
  expanded near the bodies the delay gives $\tfrac12\partial_t^2\sum mr$. The boost alone already gives the part of
  that term which depends on velocities, and the delay adds the part which depends on accelerations.
- The shifts and spaces are needed only to the order at which the ball law is linear, so they add.

## The checks

0. **The study's machinery is the model's.** The study integrates $\chi$ with its own copy of `engine/corrected.py`'s
   `trace`. With the model's own source it must give the model's grid values, to the last digit, at points picked
   across the grids (the model's grids themselves come from the engine's own `correction`). Its exact change of
   time, applied to general relativity's own metric, must give `FreeFallTurning`'s parts to the next order. This
   separates the build from the change of time. The build for bodies at rest is also written out in plain numbers
   for speed, and must be the general build to rounding.
1. **The metric from the parts, against general relativity's.** The first post-Newtonian part of $-g_{00}$, and
   $g_{0i}$ and the space, at points round the Sun and the Earth on circles.
2. **Model 2.3.** Two Suns at rest 200,000 km apart, which is The Flow Corrected's test, and the Sun and the Earth at
   rest 1 AU apart:
   - the built $q$ against $3\Phi^2 + \psi$, at the points of the correction's grids, for both;
   - the slope of $\chi$ from grids built on the built $q$, against the model's grids, round the two Suns. The Sun
     and the Earth's grids take most of an hour, and would add nothing that the comparison of $q$ at their points
     does not show: $\chi$ is $q$ added up along the same flow lines.
3. **Model 3.3.** The Sun and the Earth on circles, the J = 0 flow, round the Earth:
   - the flow slowed: the built correction with no boost, against $\mathbf u_0(\phi_T - 2U)/c^2$;
   - the moving potentials: the boost's share of the built correction, against $4\mathbf U_j/c^2$;
   - $N^2 - 1$, and the space;
   - the slope of $\chi$ along the Moon's orbit, from a `ChiTable` on the built source, against the model's table.
4. **The order.** The built correction less the model's should be the next order beyond the one the models are
   built to. So it should fall four times when $c$ is doubled. For model 3.3 at the real $c$ it is at the level of
   rounding, so there the check is made at a tenth and a twentieth of $c$; for the metric, at a hundredth and two
   hundredths. For model 2.3 the study takes the built $q$'s first post-Newtonian part, so the check is made on $q$
   itself, with every order in it, at $c$ and at twice $c$.
5. **The step and the grids.** With $\chi$'s integration step halved (2.3), and the table twice as fine (3.3), the
   built correction less the model's should stay where it was, though each table moves.
6. **Each piece is needed.** Each source is left out in turn:
   - the flow: each body's own field kept only to Newton's order;
   - special relativity: no boost, so each body's field at rest is carried along with it unchanged;
   - the rulers: not stretched;
   - the ball law: clock rates added instead of multiplied;
   - the ball law: no delay.

   For each, the study gives how far the built correction is from the model's. For model 2.3 it also runs the test
   that model 2.2 failed, a mass at 3,000 km/s past the two Suns, with the correction built with each piece and
   without it, against general relativity's path. Special relativity and the delay have nothing to do for bodies at
   rest. Leaving the flow out makes a lone body's source $4\Phi^2$, not $3\Phi^2$, which the model's formula for the
   lone body's part cannot follow, so for model 2.3 that one is compared at the level of $q$ only.

## What it can show, and what it cannot

- **It can show** that each correction the models use is what the four sources give, term by term, to the order the
  models are built to, and that none of the four can be left out.
- **It cannot show** that the corrections follow from the flow alone. The ball law is Einstein's equation, put in.
  The study uses the ball law's rules in their solved form at this order; it does not solve the ball law as an
  equation for $\chi$.
- **The coordinates** are harmonic, because the models' corrections are written in them. The flow's field is
  relabelled into them.
- **Two bodies only**, as in the models. With three bodies the part of the delay that depends on accelerations is
  not checked, as the Term by term table says.
- **It cannot make the model differ from general relativity.** The corrections it builds are the ones the models
  already use.

## Cost

The plan was about half an hour. The run took 46 minutes on 8 processes:

- The comparisons at points take about a minute.
- Model 2.3's own grids, at its step and at half of it, made by the engine's own code, take 13 minutes.
- The built grids, at the step and at half of it, and the two with a piece left out, take 31 minutes. They share the
  processes with model 3.3's tables.
- Each of model 3.3's tables takes 1.5 minutes for the model's source, and 2.5 to 3.5 minutes for a built one. Twice
  as fine, they take 6 and 13 minutes. The plan's estimate for each point of a table was twenty times too small.
- The fast masses' 36 paths take under two minutes in all.

A prototype of the build, before the study, gave model 3.3's $N^2 - 1$, flow correction and space to 1 to 5 parts in
$10^8$ at points round the Earth, and model 2.3's source to the next order, about $\Phi/c^2$ of itself. It also found
one trap: the space of a light body far from it, $(1 + GM/c^2R)^2 - 1$, must not be worked out by subtracting
nearly equal squares, or the Earth's space at the Moon is wrong in the sixth figure.

## Results

The study is `studies/corrections_from_parts.py`, and its run is
`logs/correctionsFromParts/correctionsFromParts_2026-12-14_11-45-52/summary.log`, at the models' own settings. Model
2.3's grids have 16 points for each factor of $e$ in distance and 48 round the half circle, and each flow line is
followed by the midpoint rule in steps of 0.02 of the distance to the nearer body, and again at 0.01. Model 3.3's table
has 384 radii and 96 angles, each path followed by Runge–Kutta in $\ln r$ with two steps a radius, and again at 768
radii and 192 angles. The masses are moved by `MetricCalculator`'s step at 0.2, 0.1 and 0.05 s.

### 1. The metric

With the Sun and the Earth on circles, the study takes 20 points: 16 on four rings round the Earth, from 10,000 km to
1,000,000 km, and 4 on two rings round the Sun, at 0.3 and 0.6 AU. At them the built metric differs from general
relativity's by these shares of general relativity's own:

| | $-g_{00}$'s first post-Newtonian part | $g_{0i}$ | space |
| --- | --- | --- | --- |
| at $c$ | $5.2\times10^{-8}$ | $1.2\times10^{-8}$ | $2.3\times10^{-8}$ |
| at $c/100$ | $3.3\times10^{-4}$ | $1.3\times10^{-4}$ | $2.3\times10^{-4}$ |
| at $c/200$ | $1.3\times10^{-3}$ | $5.1\times10^{-4}$ | $9.3\times10^{-4}$ |
| from $c/100$ to $c/200$ | 4.00 times | 4.06 times | 4.00 times |

The difference grows four times when $c$ is halved, so it is the next order, and at the real $c$ it is at the level of
the rounding. The build is general relativity's first post-Newtonian metric. The build for bodies at rest written out
in plain numbers, which model 2.3's flow lines use, is the general build to $2\times10^{-16}$.

### 2. Model 2.3's source

The built $q$'s first post-Newtonian part is $3\Phi^2 + \psi$ to $6\times10^{-11}$ of the size of its terms,
$3\Phi^2 + |\psi|$, at every point of the correction's grids: 1,586 points round the two Suns and 1,638 round the Sun
and the Earth, with a median of $1.2\times10^{-11}$. That is the rounding. The built $q$ itself at the real $c$, with
every order in it, is off by up to $2.4\times10^{-3}$ near the Suns, with a median of $8\times10^{-5}$, and that falls
4.00 times when $c$ is doubled: it is the next order.

Each piece left out changes $q$ by one whole term. A short check outside the study, at the same points, finds each
change to be exactly that term, to $8\times10^{-11}$ of the size of $q$'s terms:

- **The rulers not stretched:** $q$ is $3\Phi^2$, so it loses the whole of $\psi$, the binding.
- **Clock rates added instead of multiplied:** $q$ gains $2\Phi_a\Phi_b$, the ball law's own share of the products.
- **The flow left out:** $q$ gains $\Phi_a^2 + \Phi_b^2$, so a lone body's source is $4\Phi^2$ instead of $3\Phi^2$.

As shares of $3\Phi^2 + |\psi|$, the study gives:

| Left out | Two Suns: largest | median | Sun and Earth: largest | median |
| --- | --- | --- | --- | --- |
| the flow | 0.33 | 0.30 | 0.33 | 0.33 |
| the others' rulers | 0.46 | 0.013 | 0.035 | $2.2\times10^{-5}$ |
| clock rates added | 0.15 | 0.025 | 0.070 | $4.2\times10^{-5}$ |

The rulers matter most far from two equal bodies, where $\psi$ falls off as $1/r$ and $3\Phi^2$ as $1/r^2$. Near a
body, the binding is close to $\Phi_a\Phi_b$, and the ball law's share of the products is $2\Phi_a\Phi_b$. That is why,
round the Sun and the Earth, leaving out the second does twice the harm of leaving out the first in the largest
difference, and 1.9 times in the median.

### 3. Model 2.3's correction on its grids round the two Suns

The study's copy of the model's trace, given the model's own source, gives the model's grid values to the last digit
at 60 of 60 points picked across the grids (check 0). At 864 points round the Suns, from 0.002 to 4 times their
distance, the grids' part of $\nabla\chi$ is up to $3.0\times10^{19}$ m²/s, a correction to the flow of up to 334 m/s.
With the lone body's part it is up to 143 km/s, at the nearest points. The largest differences in the slope, as
shares of the grids' part's largest, are these:

| | share |
| --- | --- |
| the model with its step halved, less the model | $2.9\times10^{-5}$ |
| built, less the model | $1.4\times10^{-5}$ |
| built, less the model, both with the step halved | $1.05\times10^{-5}$ |
| built without the others' rulers, less the model | 0.29 |
| built with clock rates added, less the model | 0.57 |

The built grids are the model's to half of what halving the model's own step does. What is left does not shrink when
the step is halved, and comes from the end of each flow line. The built grid values differ from the model's by an
almost constant $1.8\times10^{18}$, which is about a part in $10^{11}$ of $\chi$ where each line ends, 2 km from a
Sun. There $U/c^2$ is 0.74, and taking the first post-Newtonian part out of the built $q$ leaves rounding at about
that level, most of it near the body, where $q$ is largest. The offset varies a little from line to line, and that is
what moves the slope. Subtracting each body's own built source before the extrapolation would most likely remove it,
but that has not been tried.

At the five places where `studies/seam_unit_lapse.py` measures the correction for the Seams pages, the built grids
and the model's agree to every figure shown:

| Place ($D$) | Stream | Correction (m/s) | Share of the flow | Angle from the flow's line | Flow (km/s) |
| --- | --- | --- | --- | --- | --- |
| (−0.3, 0.2) | left, its own | 122.875 | $4.9\times10^{-5}$ | 2.7° | 2,510 |
| (−0.3, 0.2) | right | 128.845 | $5.1\times10^{-5}$ | 17.8° | 2,510 |
| (0, 0.2) | either | 83.781 | $3.8\times10^{-5}$ | 7.1° | 2,220 |
| (−0.8, 0.2) | left, its own | 76.790 | $3.5\times10^{-5}$ | 1.7° | 2,166 |
| (−0.8, 0.2) | right | 137.986 | $6.4\times10^{-5}$ | 56.4° | 2,166 |

The places on the right are the mirror images. The correction points back along the flow, so the angle is measured
from straight back. This is The Flow Corrected's 80 to 140 m/s where the flow is 2,200 to 2,500 km/s, 2° to 7° in each
body's own region, and the Seams page's 56° behind the left body in the right body's flow.

### 4. The test that model 2.2 failed

A mass at 3,000 km/s past the two Suns, as in `studies/corrected_flow.py`. The furthest each model's path gets from
general relativity's, in metres, at steps of 0.2, 0.1 and 0.05 s:

| | One side: 0.2 s | 0.1 s | 0.05 s | Across: 0.2 s | 0.1 s | 0.05 s |
| --- | --- | --- | --- | --- | --- | --- |
| model 2.2 | 8,736 | 8,921 | 8,968 | 19,038 | 20,679 | 21,118 |
| model 2.3 as it is | 1,477.44 | 370.94 | 93.78 | 2,251.54 | 596.60 | 159.93 |
| model 2.3, its correction built | 1,477.44 | 370.94 | 93.78 | 2,251.67 | 596.73 | 160.05 |
| built without the others' rulers | 1,443 | 1,087 | 1,129 | 2,165 | 3,820 | 4,258 |
| built with clock rates added | 1,465 | 1,322 | 1,364 | 5,676 | 7,335 | 7,771 |

Model 2.3 as it is gives The Flow Corrected's figures, 1,477 m, 371 m and 94 m on one side and 2,252 m, 597 m and
160 m across, and model 2.2's 9.0 km. With the correction built, the path is within 3.3 cm of the model's own at every
step on one side, and within 13 cm across, so the difference is the correction's, not the step's. Without the
others' rulers, or with clock rates added, the mass ends 1.1 to 7.8 km out, and that does not fall when the step is
halved from 0.1 to 0.05 s.

### 5. Model 3.3

At 72 points round the Earth, 12 on each of six rings from 10,000 km to 2,000,000 km, with the Sun and the Earth on
circles, the built parts less the model's, as shares of the model's largest on each ring:

| | $N^2 - 1$ | flow correction | space | the flow slowed | the moving potentials |
| --- | --- | --- | --- | --- | --- |
| at $c$ | $7.8\times10^{-8}$ | $1.6\times10^{-8}$ | $2.8\times10^{-8}$ | $1.6\times10^{-8}$ | $2.1\times10^{-6}$ |
| at $c/10$ | $3.5\times10^{-6}$ | $1.6\times10^{-6}$ | $2.8\times10^{-6}$ | $1.6\times10^{-6}$ | $2.1\times10^{-4}$ |
| at $c/20$ | $1.4\times10^{-5}$ | $6.3\times10^{-6}$ | $1.1\times10^{-5}$ | $6.3\times10^{-6}$ | $8.4\times10^{-4}$ |
| from $c/10$ to $c/20$ | 4.00 times | 4.00 | 4.00 | 4.00 | 4.00 |

Each difference grows four times when $c$ is halved, so it is the next order. At the real $c$, about half of $N^2 - 1$'s $7.8\times10^{-8}$ is rounding,
because from $c/10$ the next order alone would give $3.5\times10^{-8}$. The moving potentials' $2.1\times10^{-6}$
comes from the outer ring, where 5 of the 12 points are in the Sun's region. There the time is counted from the Sun,
and a point's harmonic time is 0.14 s from $T$. The build takes the moving potentials at the harmonic time, and the
model takes them at $T$, which leaves the Earth's motion over 0.14 s, 4 km, to the next order. On the other rings the
moving potentials agree to $3\times10^{-8}$. General relativity's own metric, taken to the time by the study's exact
change of time, gives the model's parts to $5.1\times10^{-8}$, $1.6\times10^{-8}$ and $2.6\times10^{-8}$ (check 0).

With each source left out, at $c$:

| Left out | $N^2 - 1$ | flow correction | space |
| --- | --- | --- | --- |
| the flow | 0.21 | — | — |
| special relativity | 0.082 | 0.014 | — |
| the others' rulers | $8.7\times10^{-3}$ | — | — |
| clock rates added | 0.017 | — | — |
| the delay | $6.3\times10^{-7}$ | — | — |

A dash means no change beyond the built correction's own next order. Leaving out special relativity takes away the
whole of $g_{0i}$, and so the moving potentials.

Model 3.3's table of $\chi$ round the Earth has 384 radii, from 1,000 km to 3,000,000 km, and 96 angles. Its slope
along the Moon's orbit, at 96 angles, is a correction to the flow of up to $8.5\times10^{-4}$ m/s. The differences in
that slope, as shares of the model's largest, are these:

| | largest | root mean square |
| --- | --- | --- |
| built, less the model | $1.5\times10^{-7}$ | $5.3\times10^{-8}$ |
| the model with its table twice as fine, less the model | $7.7\times10^{-8}$ | $5.9\times10^{-8}$ |
| built, less the model, both twice as fine | $3.5\times10^{-7}$ | $1.1\times10^{-7}$ |
| the flow left out | 0.20 | 0.20 |
| special relativity left out | $9.7\times10^{-3}$ | $6.9\times10^{-3}$ |
| the others' rulers left out | $2.3\times10^{-4}$ | $2.3\times10^{-4}$ |
| clock rates added | $4.7\times10^{-4}$ | $4.7\times10^{-4}$ |
| the delay left out | $6.3\times10^{-7}$ | $4.4\times10^{-7}$ |

The built table differs from the model's by about twice the model's own table error, and by more when both are twice
as fine. A second computation of the two coarser tables, made outside the study, shows why. The difference is not
smooth round the orbit. Its sideways part changes sign from one angle to the next, at up to $10^{-7}$, so it is noise:
the rounding in the built $N^2 - 1$, which differs from one path to the next. The slope's sideways part is a difference
between neighbouring paths, so a finer table shows more of it. $\chi$ itself is the model's to $2\times10^{-8}$, the size of
the next order and the rounding together. The difference is a correction to the flow of at most $3\times10^{-10}$ m/s. The
smallest piece left out, the delay, moves the table by $6.3\times10^{-7}$, four times the noise on the coarser table and
twice the noise on the finer one.

## What the run shows

- **The four sources give general relativity's first post-Newtonian metric** for bodies that move, in harmonic
  coordinates, to the next order.
- **The corrections built from them are the ones the models use.** Model 2.3's source is $3\Phi^2 + \psi$ to the
  rounding. Its correction on the grids is the model's to half the model's own step error. Model 3.3's flow slowed,
  moving potentials, $N^2 - 1$ and space are the model's to the next order, and its table is the model's to the
  noise of the build.
- **Model 2.3's published test comes out the same.** With the correction built, the fast mass follows model 2.3's own
  path to within 3 cm on one side and 13 cm across, and ends 94 m and 160 m from general relativity's path.
- **None of the four can be left out.** Each one left out changes some correction by far more than the built
  correction differs from the model's:
  - leaving out the flow changes it by a fifth to a third;
  - leaving out special relativity changes it by 8 per cent, and takes away all of the moving potentials;
  - leaving out the rulers takes away the whole of the binding;
  - adding clock rates does twice that harm near a body;
  - leaving out the delay changes it by about a part in a million round the Earth.

## Where it falls short

- **The ball law is put in, in its solved form at this order:** clock rates multiply, the shifts and spaces add, and
  each body's field is delayed. These rules are Einstein's equation at this order. The study does not solve that
  equation.
- **The coordinates are harmonic,** by choice, because the models' corrections are written in them.
- **Two bodies only.** With three, the part of the delay that depends on accelerations is not checked.
- **Model 2.3 is checked on its grids round the two Suns only.** Round the Sun and the Earth, only its source is
  checked. With the flow left out it is compared at the level of $q$ only.
- **Each comparison has a floor of its own.** For model 2.3's grids it is the rounding left at the end of each flow
  line, at half the model's step error. For model 3.3's table it is the rounding noise in the built source, at up to
  twice the table's own error. Neither floor comes near the size of any piece left out, except that the delay is only
  twice the noise on the finer table. The delay shows clearly at points, at eight times the built correction's
  difference.
- **The Moon and light past Jupiter were not rerun** with the built correction.
- **Two checks were made outside the study:** that each piece left out changes $q$ by exactly one term, and the
  profile of the table's noise round the orbit.
- **The study cannot make the models differ from general relativity.** The corrections it builds are the ones they
  already use.

## Against the two flows note's list

A separate session's note, `notes/moving-streams-design.md` on branch `claude/stoic-thompson-075cf5` (not merged),
lists eight numbers that its route and this one should share. Its study, `studies/streams_pair.py`, is exact. Where
this study's numbers can be compared with that list, they agree.

1. **The −6 splits as −4 from the products and −2 from the binding.** This agrees. Near the Earth, adding clock rates
   does twice the harm of leaving out the rulers, to three figures, in four places:
   - $-g_{00}$'s first post-Newtonian part ($8.57\times10^{-2}$ against $4.28\times10^{-2}$);
   - model 3.3's $N^2 - 1$ ($1.73\times10^{-2}$ against $8.65\times10^{-3}$);
   - its table ($4.66\times10^{-4}$ against $2.33\times10^{-4}$);
   - model 2.3's source round the Sun and the Earth ($6.97\times10^{-2}$ against $3.49\times10^{-2}$).
2. **Clock rates added (its rule K): a pair's own orbit cannot see it, but a third body should.** This agrees. The fast
   mass ends 1.4 km out on one side and 7.8 km across, against 94 m and 160 m. The note's residual of 0.19 in the ball
   law, and the pair's orbit, are not in this study.
3. **The rulers not stretched (its rule 0) leave out the binding, and $q$ loses $\psi$.** This agrees exactly: with
   the rulers not stretched, the built $q$ is $3\Phi^2$ to $8\times10^{-11}$. The pair's $A = -3 + 3\nu$ is not in
   this study.
4. **The pair along the line has 5 units, 0 of them from the accelerations in the delay.** The pair is not in this
   study. Away from it, the delay's accelerations are not zero. At the study's points round the Sun and the Earth
   they are $2.9\times10^{-6}$ of $-g_{00}$'s first post-Newtonian part, and round the Earth they are
   $6.3\times10^{-7}$ of model 3.3's $N^2 - 1$ and of its table's slope.
   That fits the note: each body's acceleration points along the line to the other body, so the slope of its delay
   term is zero at the other body, but not at a third.
5. **The boost gives $g_{0i} = -4Uv_i$ and $\psi$'s kinetic part exactly.** This agrees. Without the boost, $g_{0i}$
   is lost entirely. The boost's share of the built flow correction is the model's $4\mathbf U_j/c^2$ to
   $3\times10^{-8}$ in the Earth's region. On the far ring it differs by $2.1\times10^{-6}$, which is the next order.
6. **$\chi$ round two Suns: about 80 to 140 m/s, 2° to 7° from the flow, and up to 56° sideways.** This agrees. The
   built grids give 77 to 138 m/s, 1.7° to 7.1° in each body's own region, and 56.4° behind the left body in the right
   body's flow. The model's grids give the same, to every figure shown.
7. **Light along the line, 0.2 $D$ from it.** This is not in this study.
8. **The published figures.** The fast mass agrees. Model 2.3 gives 94 m and 160 m and model 2.2 gives 9.0 km, and the
   built correction gives the same to within 13 cm. The Moon's turn and light past Jupiter were not rerun. The built
   table's slope along the Moon's orbit is the model's to $1.5\times10^{-7}$ of itself, a correction to the flow of
   $1.3\times10^{-10}$ m/s.

Nothing in the list disagrees with this study.

## The three places in the pages

The site describes step 3.3's corrections in three ways:

- Prior Work (`docs/references/prior-work.md`, line 45): "with the flow's corrections shown to be the momentum
  constraint and Raychaudhuri's equation in this slicing".
- The Model, Step by Step (`docs/conclusion/step-by-step.md`, line 100): "Einstein's momentum constraint and
  Raychaudhuri's equation are what fix them."
- What Comes From Outside (`docs/conclusion/from-outside.md`, line 128): "Argued, not derived. … No study solves the
  ball law for them."

This study settles two things about them.

- **The corrections can now be derived.** Built from the four sources, they are the corrections the models use, to
  the next order. "Argued, not derived" is out of date. "No study solves the ball law for them" is still true,
  because the study uses the ball law's rules at this order, not the equation itself.
- **The momentum constraint and Raychaudhuri's equation do not fix the corrections on their own.**
  `studies/flow_field_equations.py` shows that the corrections satisfy both equations. Its own notes say that the
  momentum constraint fixes only the correction's curl. They also say that Raychaudhuri's equation in empty space
  cannot see $\psi$'s $1/r$ parts, which hold the bodies' kinetic and binding energy and are harmonic away from the
  bodies. This study shows where those parts come from: the kinetic part from special
  relativity's boost, and the binding from the others' rulers. Leaving the rulers out takes the whole of $\psi$ out of
  model 2.3's source, and puts the fast mass 1.1 km and 4.3 km from general relativity's path. So "what fix them" is
  too strong, and "shown to be" holds only in the sense of "shown to satisfy".

One description that fits all three places: the corrections are built from the four sources
(`studies/corrections_from_parts.py`), with the ball law put in through its rules at this order. They satisfy the
momentum constraint and Raychaudhuri's equation. Those two equations fix the corrections away from the bodies, except
for the bodies' kinetic and binding energy, which special relativity and the others' rulers supply.

The pages have not been changed.
