# Carrying space's trace-free part as a field: a design note

December 2026. This is a working note, not a website page. It proposes how the model could carry the trace-free part of
space's evolution as a field on a grid, instead of putting general relativity's quadrupole physics in by formula. It
covers the field's equation, the grid, the boundaries that let waves leave, the checks, and the smallest first
experiment. The first experiment has since been built (`engine/wave_field.py`, `studies/wave_field.py`); the
section "What the first experiment found" at the end gives its results, and two corrections it made to this design.

## Where things stand

Today the model's space is built from the constraints, at the first order beyond Newton. This note first said that
space was conformally flat at that order, so that its trace-free part was zero. It is not: in a tide the free-fall
slicing gives it a Cotton–York part (`notes/second-order-design.md`, step A). What it lacks is the part sourced by the
field's own stress, which general relativity's space gains at the second order. Waves enter in two ways, both put in:

- `engine/radiation.py` `BinaryWave` gives the far wave from the quadrupole formula at the retarded time
  (`studies/binary_waves.py`).
- The radiation reaction is Burke and Thorne's potential, carried by the flow (`ReactionFlow`, `EIHBinary`;
  `studies/flow_reaction.py`, `studies/binary_inspiral.py`).

`engine/wave_source.py` already derives the equation the field would obey. In the model's slicing ($N = 1$, shift
$-\mathbf u$), the trace-free part of Einstein's evolution equations, taken far from the bodies and to first order in
the wave, is

$$
\frac{1}{c^2}\frac{\partial^2 h^{TT}_{ij}}{\partial t^2} - \nabla^2 h^{TT}_{ij} = \frac{16\pi G}{c^4}\,\tau^{TT}_{ij},
$$

The flow drops out of it, because $D_iu_j + D_ju_i$ has no TT part. The source $\tau_{ij}$ is the bodies' momentum
flux plus the field's own stress, and only the two bodies' cross term radiates. `wave_source.py` integrates that
source in prolate spheroidal coordinates and gets the quadrupole formula to 10⁻⁶. What has never been done is to carry
the field: to step $h$ forward in time on a grid, so that the wave comes out of the equation rather than out of a
formula.

## The design choices

### 1. Not a grid in the orbital plane

The simulation is a plane, and the obvious grid is that plane. But a wave equation solved in two dimensions is the
field of line sources, not point sources. It falls off as $r^{-1/2}$, not $r^{-1}$, it leaves a tail behind every
pulse, and its energy flux has the wrong dependence on frequency. Every check below would fail by construction.

The grid should therefore be two-dimensional but describe three-dimensional space: **one grid in $(r, \theta)$ for
each azimuthal number $m$.** Any field can be written as $\sum_m f_m(r, \theta, t)\,e^{im\varphi}$, and in flat space
each $f_m$ obeys the three-dimensional wave equation with the term $-m^2 f_m/(r^2\sin^2\theta)$. That is exact, with no
symmetry assumed. The orbital plane is $\theta = \pi/2$ on every grid, so the viewer can still show the field in the
plane as $\sum_m f_m(r, \pi/2)\,e^{im\varphi}$.

How many $m$ are needed depends on what is carried (next section). A Cartesian component's $m$ is its azimuthal
number as a function, which for a tensor is not the wave's: the wave's own number is the component's $m$ plus its spin
weight (2 for $H$ below, 0 for the trace parts). At the leading order, a binary's waves are in $H$'s $m = 0$ and the
trace parts' $m = \pm2$. The next order, for unequal masses, adds $H$'s $m = \pm1$ and the trace parts' $m = \pm1, \pm3$.

So two grids reach the leading order, and four reach the waves' next order. That next order is the open item in Part
5 ("What is left").

### 2. What is carried

The TT projection is not local in space, so a grid cannot carry $h^{TT}$ directly. The standard way round this is the
right one here. In harmonic gauge, each Cartesian component of the trace-reversed perturbation $\bar h_{ij}$ obeys a
scalar wave equation with source $\tau_{ij}$. The grid carries those components, and the TT part is taken only where
it is read. Far away that is algebraic: project across the direction $\mathbf n$ and remove the trace.

For a binary in the plane $z = 0$, reflection in that plane makes $\bar h_{xz}$ and $\bar h_{yz}$ odd in $z$. This
note first said it makes them zero, which is wrong: they vanish in the plane but not off it, and the field's stress
gives them a source there. They carry nothing at the leading order, and the first four experiments do without them,
but the waves' next order needs them (the fifth experiment's correction, below). They are carried as
$Q = \bar h_{xz} + i\bar h_{yz}$, which turns with the angle once, so its $m$-th part goes as $e^{i(1-m)\Omega t}$.
The rest are $\bar h_{xx}$, $\bar h_{xy}$, $\bar h_{yy}$ and $\bar h_{zz}$. It is simpler to carry the combinations
$H = \bar h_{xx} - \bar h_{yy} + 2i\bar h_{xy}$, $\bar h_{xx} + \bar h_{yy}$ and $\bar h_{zz}$. A binary turning
at $\Omega$ makes $H(\mathbf x, t) = e^{2i\Omega t}H(\text{turned }\mathbf x, 0)$, so $H$'s $m$-th part goes as
$e^{i(2-m)\Omega t}$ and radiates at $2\Omega$ in $m = 0$. The trace parts go as $e^{-im\Omega t}$ and radiate in
$m = 2$. (This note first said the reverse, and the first experiment corrected it.) Each grid point carries the field and its rate,
in first-order form, stepped by the method of lines (fourth-order differences in space, RK4 in time).

The model's own variables are $(\gamma, K)$ in its slicing. Carrying $\bar h$ in harmonic form is a choice of gauge for
the field only. Far away the TT part is the same in any slicing, and the far checks below test only that. Near the
bodies the two differ at the second order beyond Newton, which the model's space does not yet reach. Carrying the
model's own trace-free $(\gamma, K)$, with the flow's advection (the Lie derivative along $\mathbf u$), is a later
step, and these runs are what it would be checked against.

### 3. The source on a grid

$\tau_{ij}$ is $\sum m v_iv_j\,\delta(\mathbf x - \mathbf z)$ plus the field stress
$(g_{1i}g_{2j} + g_{2i}g_{1j} - \delta_{ij}\,\mathbf g_1\cdot\mathbf g_2)/4\pi G$. Both are singular at the bodies.
Smear each body over a kernel of width $w \ll a$, with $\mathbf g$ from the smeared density, so that the source keeps
its conservation law. Then the far field depends only on the source's integral, which is $\frac12\ddot Q_{ij}$
whatever $w$ is. Check this by halving $w$.

The azimuthal parts $\tau_m(r, \theta)$ are taken at each step by a fast Fourier transform in $\varphi$ of the source
sampled on rings. That is cheap, because the source falls off as $r^{-4}$ and so needs few rings.

### 4. The grid

- **Radius.** Stretched, $r = r_0\sinh(s)$ or logarithmic. It goes from inside the bodies' smearing (about $0.01a$)
  out to several wavelengths.
- **Wavelength.** At $x = (GM\Omega)^{2/3}/c^2$ the wavelength is $\lambda/a = \pi/\sqrt x$: 31 at $x = 0.01$, 14 at
  $x = 0.05$.
- **Reading.** The wave is read at 5 to 10 wavelengths, so the grid reaches about 20 wavelengths, or 300–600 $a$.
- **Angle.** $\theta$ is uniform, with 32 to 64 points from axis to axis. On the axis, $f_m \propto \sin^{|m|}\theta$
  sets the regularity condition, which is easiest to impose by extending the grid across the axis with parity
  $(-1)^m$. (As built, the angle is held by modes instead: one $(\ell, m)$ per row of the grid. In flat space the
  modes do not mix, so that is exact and the axis needs no care. A background that mixes them would need the points.)
- **Time step.** The time step is set by the innermost cell: $\Delta t \approx 0.5\,\Delta r_{\min}/c$. At
  $v/c = 0.1$ that is about 3000 steps an orbit. Each grid is about $400\times64$ points with three components, so
  numpy runs a few hundred orbits in minutes.

### 5. Boundaries that let waves leave

There are three options, in increasing cost:

1. **Sommerfeld's condition**, $\partial_t(rf) + c\,\partial_r(rf) = 0$, at the outer edge. It is exact for a
   spherical wave with $\ell = 0$. For the quadrupole ($\ell = 2$) it reflects a share of about $1/(kr)^2$ of the
   wave: $2.5\times10^{-4}$ at ten wavelengths.
2. **Bayliss and Turkel's second-order condition.** It removes the reflection of every $\ell \le 2$ at leading order,
   for the price of second derivatives on the edge. With the field split by $m$, and its $\ell$ content known, this
   is the natural choice.
3. **An absorbing layer** (a perfectly matched layer, or simply a sponge in which the field is damped towards zero)
   over the outer few wavelengths. It is robust, and does not care about $\ell$.

Recommendation: start with Sommerfeld's condition behind a sponge layer two wavelengths thick. Measure the reflection
rather than trust it. Run the same case with the outer edge 1.5 times further out. A reflected wave reaches the
reading sphere later in the larger grid, so the difference between the two runs at the reading sphere is the
reflection. Require it below 10⁻³ of the wave. Move to Bayliss–Turkel only if the sponge costs too many points.

(Compactified hyperboloidal slices take the grid to infinity and need no boundary at all. They are the clean answer,
but they change the time coordinate, which collides with the model's own time. That is for later, if ever.)

## The checks

Every check compares something carried by the grid with something the repository already computes another way.

| Check | Grid quantity | Compared with | Target |
| --- | --- | --- | --- |
| Quadrupole formula, amplitude and phase | $h_+$, $h_\times$ at the reading sphere, on the axis and in the plane | `BinaryWave.plus` (in the plane), $(2G/c^4r)\ddot Q$ on the axis | 10⁻³ in amplitude, 10⁻³ rad in phase |
| Quadrupole power | flux $\frac{c^3}{32\pi G}\oint\langle\dot h^{TT}_{ij}\dot h^{TT}_{ij}\rangle r^2d\Omega$ | $\frac{32}{5}G\mu^2a^4\Omega^6/c^5$ | 10⁻³ |
| Smearing | the same with $w$ halved | itself | unchanged to 10⁻⁴ |
| Boundaries | the reading sphere with the edge moved out | itself | reflection below 10⁻³ |
| Peters' inspiral, circular | the binary's energy drained at the flux the grid measures (balance, not a local reaction) | `binary_waves.py`'s circular check, $a^4 = a_0^4 - \frac{256}{5}\frac{G^3m_1m_2M}{c^5}t$ | as `binary_waves.py` |
| Peters and Mathews, eccentric | energy and angular momentum fluxes over an orbit at $e = 0.6$ | `binary_waves.py`'s eccentric check and `binary_inspiral.py`'s | 10⁻³ |
| The pulsar | $dP/dt$ for PSR B1913+16 from the grid's flux | `binary_inspiral.py`, −2.40263 × 10⁻¹² | 10⁻³ |
| The waves' next order (the payoff) | flux with $m = 1, 3$ and the source to the first order beyond Newton | GR's $1 - (743/336 + 11\eta/4)x$, against the model's present $1 + (2 - 2\eta)x$ (`binary_inspiral.py`) | the sign and size of the $x$ term |

The first five reuse the studies' own binaries: `engine/radiation.py` `Binary` for Newton and `EIHBinary` for EIH.
That way the grid can be checked against `binary_waves.py` and `binary_inspiral.py` with identical orbits.

The last row is why the field is worth carrying. The quadrupole formula cannot give the waves' next order, but a grid
carrying the whole source gives it on its own, from the octupole and current quadrupole. The catch is that it also
needs the source itself to the first order beyond Newton. That is the model's own second-order terms near the bodies,
the second open item in Part 5.

### What the field does not do yet: the reaction

At first the binary loses energy at the flux measured far away. That is a balance, not a force. A local reaction
would read the time-odd part of the field at the bodies, which is $(v/c)^5$ of the field there. At $v/c = 0.1$ that is
10⁻⁵, so the grid's dispersion error near the bodies would have to be well below 10⁻⁵ of the near field. That is a
separate experiment, to be judged after the far checks pass. The Burke–Thorne potential the flow carries now stays the
model's reaction until then.

## The smallest first experiment

**One component ($H$, in $m = 0$), flat space, a Newtonian circular binary on a given path, no reaction.** (As
built, $P$ and $Z$ in $m = 2$ were carried too, because they cost little and the power needs them.)

0. **Step zero, the grid alone.** Use a smooth source, a Gaussian blob of width $a/2$ whose second moment turns at
   $\Omega$, with a prescribed $\ddot Q$. Read $H$ at 5, 7 and 10 wavelengths and compare with the quadrupole formula
   for that $\ddot Q$. This tests the stepping, the axis and the boundary with no singular source. Halve $\Delta r$
   and $\Delta\theta$, and move the edge out.
1. **The binary's source.** Two 1.4-solar-mass bodies at $x = 0.01$, smeared at $w = 0.05a$, with the cross field
   stress included. Compare $h_+$ on the axis and in the plane with `BinaryWave`, and the flux with the quadrupole
   power. Halve $w$. The test that the cross stress matters is to drop it: the wave should fall to half, as
   `wave_source.py` notes for a circular orbit.

Done when the amplitude and the flux agree to 10⁻³, the reflection is below 10⁻³, and halving the grid and the
smearing changes neither. It would be about 300 lines:
- `engine/wave_field.py`: the grid, the stepper, the boundary and the reading.
- `studies/wave_field.py`: the two cases and the summary, writing to `logs/modelChecks/waveField_<datetime>/`.
- A backgrounds file of $h_+$ in the plane, so the viewer can show the wave leaving the binary.

It should run in a few minutes.

After that, in order:
- add $m = 0$, and the eccentric case;
- drive the binary by the measured flux (Peters, the pulsar);
- add $m = 1$ and $m = 3$, with unequal masses;
- try the source at the first order beyond Newton.

## Risks

- **Rounding.** The source's integral is $\frac12\ddot Q$ only if the smeared source keeps its conservation law to
  rounding. A source sampled on a polar grid will not, exactly. If step 1 shows a leak, compute the source's $\ell = 2$
  moment directly and correct it, as `wave_source.py`'s spheroidal grid does by quadrature.
- **The near zone.** Within a wavelength, $\bar h$ in harmonic form is not the model's space. Anything plotted there
  should say so, or wait for the model's own trace-free $(\gamma, K)$.
- **Cost of an inspiral.** Peters' check from 200 km to 60 km takes thousands of orbits at 3000 steps an orbit. Run it
  at larger $x$, or measure the flux over a few orbits at several radii and integrate Peters' equation from those
  rates.

## What the first experiment found

Built as `engine/wave_field.py`, the stepper, and `studies/wave_field.py`, the cases. The run is
`logs/modelChecks/waveField_2026-12-11_20-20-03/`, with the output in `notes/review/scratch/wave_field.txt`.

**What was run.**
- **The binary:** two 1.4-solar-mass bodies on Newton's circle at $x = 0.01$ ($a = 414$ km).
- **What is carried:** $H$ in $m = 0$ ($\ell = 0, 2, 4$), and $P$ and $Z$ in $m = 2$ ($\ell = 2, 4$).
- **The grid:** a stretched radial grid, 0.025 $a$ near the centre and 0.75 $a$ far out (41 points a wavelength),
  with fourth-order differences and RK4.
- **The edge:** Sommerfeld's condition behind a sponge 4 wavelengths wide, with the edge at 16 wavelengths.
- **The reading:** at 4 wavelengths, after 44 wave periods.

**The grid.**
- **Step zero:** a smooth source matches the exact outgoing solution to 2 × 10⁻⁴ in amplitude and 7 × 10⁻⁵ rad in
  phase.
- **The binary:** every mode matches the exact solution for its own projected source to 10⁻³.
- **Convergence:** with both steps halved, H's far amplitude changes by 1 × 10⁻⁵. With the edge moved out to 24
  wavelengths, it changes by 2 × 10⁻⁵.

**Against the quadrupole formula.**

| Case | H's far amplitude over the formula's | Power over the formula's |
| --- | --- | --- |
| Smeared bodies, $W = 0.1$ | 0.96826 | 0.93670 |
| The same, grid halved | 0.96824 | 0.93667 |
| $W = 0.05$ (grid halved) | 0.99083 | 0.98089 |
| Point bodies, by Richardson's rule in $W^2$ | **0.99836** | **0.99585** |
| Without the cross stress (the control) | 0.49907 | 0.24907 |
| $x = 0.0025$, $W = 0.1$ | 0.96957 | 0.93985 |

- **The control:** without the cross stress the wave is half and the power a quarter, as `wave_source.py` predicted.
  So the field's own stress makes half of a circular binary's wave on the grid as well.
- **What is left:** for point bodies, $-1.6\times10^{-3}$ in amplitude and $-4.2\times10^{-3}$ in power at $x = 0.01$.
  It goes as $x$: the $x = 0.0025$ run shrinks it in that proportion. Taken to $x \to 0$, both come to 1.0001.
  - The leftover is the source's size against the wavelength, an effect of the next order.
  - With a source of Newton's order only, it is not GR's next-order correction to the wave. That needs the source to
    the first order beyond Newton, the design's last step.
- **$P$ and $Z$:** their far amplitudes are $3\times10^{-4}$ of H's, as the next order expects.
- **In the orbital plane:** at 3 wavelengths, h+ has the quadrupole formula's pattern, `engine/radiation.py`'s
  $(G/c^4r)(e\ddot Qe - \ddot Q_{zz})$, to $6\times10^{-5}$ of its size.

**Two things the design had wrong.**
1. **Which modes radiate.** It was the other way round, as corrected above: $H$ radiates in $m = 0$, the trace parts in
   $m = 2$.
2. **Smeared bodies.** Bodies smeared and held rigid, with no stress of their own against the other's tide, do not
   keep the source's conservation law exactly.
   - Their source's integral is $\frac12\ddot Q(1 - 3.1W^2)$. So the far wave depends on the smearing as $W^2$ (3% at
     $W = 0.1$), not "not at all".
   - Richardson's rule in $W^2$ removes it, as above.
   - A source with each body's internal stress, or one projected straight from point bodies, would not need it.

**On the boundary.** Sommerfeld's condition behind a short sponge (2 wavelengths at strength 3) reflected 3 × 10⁻³ of
an $\ell = 2$ wave. That is enough to spoil a reading at 10⁻³. Four wavelengths at strength 10 reflect 2 × 10⁻⁴. The
reflection of the start-up transient comes back later, so a reading has to wait for it to pass. That is why the run
lasts 44 periods.

**Next.**
- Add $m = 0$ for P and Z (their non-radiating part) and the eccentric orbit.
- Drive the binary by the measured flux (Peters, the pulsar).
- Then add unequal masses ($m = \pm1, \pm3$), and the source to the first order beyond Newton.

## The second experiment: the binary driven through the flow at the grid's strength

Built as `studies/wave_field_inspiral.py`. The run is `logs/modelChecks/waveFieldInspiral_2026-12-11_20-51-40/`, with
the output in `notes/review/scratch/wave_field_inspiral.txt`.

**The chain.** Every link is the model's own:
1. **The potential.** The heavy body's river, plus the reaction's change $d\phi$. That comes from Bernoulli's
   equation $\partial_t d\phi + \mathbf u\cdot\nabla d\phi = -\kappa\Phi_{RR}$, where $\Phi_{RR}$ is Burke and
   Thorne's potential (`ReactionFlow`).
2. **The flow.** $\mathbf u + \nabla d\phi$.
3. **The movement.** The model's own momentum step, $d\mathbf x/dt = \mathbf u + \mathbf w$ and
   $d\mathbf p/dt = -\nabla(\mathbf u\cdot\mathbf p)$.
4. **The clock.** $1/\gamma(w)$: the body's speed through its space.

The only new piece is $\kappa$. It is the power the wave grid measures for a binary of the same masses at the same
separation, over the quadrupole formula's. So the reaction comes in at the strength of the waves the grid carries, not
at a formula's. The grid used a radial step of 0.00625 $a$ near the centre, as the heavy body at 0.09 $a$ needs, with
point bodies by Richardson's rule in the smearing.

**The run.** A 1-solar-mass body round a 10-solar-mass one, at `flow_reaction.py`'s two radii, for 60 orbits at 8000
steps an orbit. Each rate is taken less a control run without the reaction.

| $GM/c^2r$ | $\kappa$ | $dr/dt$ over $\kappa\times$ Peters, less 1 | $dE/dt$ over $-\kappa\times$ quadrupole power, less 1 | Clock against GR's $\sqrt{1-3GM/c^2r}$ |
| --- | --- | --- | --- | --- |
| 0.004 | 0.99625 | $1.3\times10^{-2}$ | $6.0\times10^{-3}$ | $8\times10^{-9}$ |
| 0.002 | 0.99801 | $6.2\times10^{-3}$ | $3.0\times10^{-3}$ | $9\times10^{-10}$ |

- **The rates.** Both differences halve with $GM/c^2r$. They are the first-post-Newtonian gap between GR's orbit
  energy and a leading-order reaction, which `flow_reaction.py` found too. The orbit loses energy at the rate the
  grid's waves carry it away, to that order.
- **$\kappa$.** $1 - \kappa$ also halves with $GM/c^2r$. It is the Newtonian source's finite size, not GR's next
  order.
- **The clock.** The body's clock, set by its speed through the flow, keeps GR's rate for a circular orbit to $10^{-8}$
  orbit by orbit while the orbit shrinks.

**Not done here.**
- **The reaction is not read from the grid's field at the bodies.** The grid sets its strength only, by energy
  balance.
- **The pulsar.** It has comparable masses. The flow's reaction is run here in the light-body form `flow_reaction.py`
  uses, so the pulsar stays with `binary_inspiral.py`'s EIH motion.

## The third experiment: the reaction read from the field at the bodies

Built as `studies/wave_field_reaction.py`. The run is `logs/modelChecks/waveFieldReaction_2026-12-12_02-16-01/`, with
the output in `notes/review/scratch/wave_field_reaction.txt`. The grid's step stays under $0.0085a$ out to the light
body, and the far amplitudes are read after 20 periods (see "Two grid problems found" below).

**What pulls.** The part of a linear field that does work on its source is half the retarded field less the advanced.
For each mode this is $C\,j_\ell(kr)$, a standing wave that is regular at the centre. $C$ is the outgoing amplitude that
the grid reads far out. So the grid gives the reaction field at the bodies.

At the leading order, $(v/c)^5$, three parts of the field pull:
- $A = \bar h^{00}$, in $\ell = 2$, with source $\rho c^2$;
- $B = \bar h^{0i}$, in $\ell = 1$, with source $\rho c\,v^i$;
- $D = \bar h^{ij}$, its uniform $\ell = 0$ part, with the source `wave_field.py` already carries.

The grid now carries the first two as well.

**Into the model.** A change of the time and space coordinates takes $B$ and $D$ into the lapse. The whole reaction
then becomes one potential:

$$\Phi = -\tfrac{c^2}{2}\left[\tfrac12 A + \tfrac2c\,\partial_t\beta + \tfrac{1}{2c^2}\,x\cdot\ddot D\cdot x\right],\qquad B = \nabla\beta.$$

For point bodies this is exactly Burke and Thorne's potential. The three parts enter with weights $+\tfrac16$,
$-\tfrac53$ and $+\tfrac52$, so the uniform stretching $D$ carries most of it. The potential goes into the flow by
Bernoulli's equation (`ReactionFlow`), as before. So the chain runs from the field at the bodies, to the potential, to
the flow, to the motion and the clock. Nothing in it is set by the power far away.

**The check.** The orbit's energy loss is compared with the TT power through a far sphere. That power comes from other
modes of the field ($H$, $P$ and $Z$ in $\ell = 2$ and 4). The two can agree only because the field keeps its source's
conservation law.

| $GM/c^2r$ | Potential over Burke–Thorne | Far power over quadrupole ($\kappa$) | $dE/dt$ over far power, less 1 | $dr/dt$ over Peters, less 1 | Clock |
| --- | --- | --- | --- | --- | --- |
| 0.004 | 0.997771 | 0.996256 | $7.6\times10^{-3}$ | $1.09\times10^{-2}$ | $8\times10^{-9}$ |
| 0.002 | 0.998883 | 0.998010 | $3.9\times10^{-3}$ | $5.1\times10^{-3}$ | $9\times10^{-10}$ |

- **Energy balance holds at the leading order.** The orbit loses energy at the rate the far waves carry it off. The gap
  halves when $GM/c^2r$ halves (7.6 to 3.9 parts in a thousand), as a first-post-Newtonian gap should. The rates
  change by less than $10^{-5}$ between 8000 and 4000 steps an orbit.
- **What is left of the source is of the order beyond.** $1 - \text{potential}$ (2.2 and 1.1 parts in a thousand) and
  $1 - \kappa$ (3.7 and 2.0) both halve with $GM/c^2r$. They are the leading-order source's own size against the
  wavelength, which belongs with the order the model and the source do not yet keep.
- **Each part matches its formula** to within $1.7\times10^{-3}$, and the grid matches the exact outgoing solution for
  the same source to $2\times10^{-6}$ in every part. The potential's phase is $6\times10^{-7}$ rad.

**Two grid problems found.**
- **The light body was under-resolved.** With the step widening over 160 points from the centre, the light body sat
  where the step was $0.056a$, about one point across its narrowest smearing. With 2400 points the step there is
  $0.0085a$. At 1200 and 2400 points the exact solution's parts agree to six figures, and the grid moves toward them.
  The previous experiment's $\kappa$ is unchanged to $10^{-6}$.
- **The sponge's reflection turned the $\ell = 1$ far reading.** The sponge's reflection comes back to the reading
  radius after 22 periods. From then on, $V$'s far reading turned by $1.8\times10^{-3}$ rad in three steps, 8 periods
  apart. The field at the bodies did not change ($10^{-5}$ throughout). The other parts were hardly affected. Reading at
  20 periods, before the reflection, removes it.

**Not done.**
- **The standing wave's next term.** The potential uses only the standing wave's first term in $kr$.
- **The shrinking orbit.** The field is read for the orbit at its start, and its turning follows the body.
- **The pulsar.** Done in the next experiment, with both bodies moved by the model's motion (EIH).

## The fourth experiment: an eccentric orbit and the pulsar

Built as `studies/wave_field_eccentric.py`. The run is `logs/modelChecks/waveFieldEccentric_2026-12-12_08-13-27/`, with
the output in `notes/review/scratch/wave_field_eccentric.txt`. The convergence run is `..._09-05-50`, with its output in
`notes/review/scratch/wave_field_eccentric_converge.txt`.

**What an eccentric orbit adds.**
- **Every harmonic.** A circle's field turns rigidly at twice the orbit's frequency. An eccentric orbit's field repeats
  each orbit but changes shape on the way round, so it has every multiple $n\Omega$ of the orbital frequency.
- **The trace.** An eccentric pair's distance changes, so the trace of its second moment, $I_{xx} + I_{yy} = \mu r^2$,
  changes too. The field then has parts that a circle leaves still: the $m = 0$ modes, and $P$'s and $Z$'s monopoles.

**The grid, one harmonic at a time.** The source repeats every orbit, so it is a sum of harmonics, and each harmonic of
the field obeys the wave equation at its own frequency. `engine/wave_field.py` `harmonicField` solves that equation on
the same stretched radius, with the same fourth-order differences as the stepped grid, for each frequency at once. At
the edge the outgoing wave is imposed exactly, so nothing reflects and the edge can sit just past the source.

Stepping in time cannot reach the pulsar. Its orbit is about a thousand times smaller than its wavelength, so a time
step small enough for the bodies would be about a millionth of a wave period. Each harmonic is checked against the
exact outgoing solution, as the stepped grid was. They agree to $10^{-8}$ of the largest mode in every mode and
harmonic.

**The source.** It is `wave_field.py`'s smeared bodies and cross stress, with the bodies on Newton's ellipse. It is
sampled at 128 times round the orbit and split into harmonics up to $n = 40$. Point bodies come from Richardson's rule
applied to the field itself. The field is linear in the source, whereas the energy is quadratic in it, so applying the
rule to energies left a residual of $10^{-2}$ at $e = 0.6$.

**Only the trace-free parts pull.** The trace of $I$ also enters $a$, $b$ and $d$. At this order, though, GR also has
the products of those trace parts with Newton's potential, and a linear field does not hold them. Without those
products, the trace parts would do work over an orbit that GR's binary does not lose. By my expansion of the retarded
field this is $-(G/6c^5)\langle(I_{xx}+I_{yy})'''^2\rangle$; I have not checked it numerically. Together with the
products, the trace parts amount to a uniform stretch of space and a shift of time, which a change of coordinates
removes. The trace-free parts carry the waves (only they reach far away), and they are what is read here. From them
the potential is exactly Burke and Thorne's for point bodies, on any orbit.

**The balance on the ellipse.** The work and torque that the field's potential does on the two bodies over an orbit
are compared with the energy and angular momentum that the grid's waves carry off.

| Orbit | $GM/c^2a$ | Waves' energy over Peters–Mathews | Waves' angular momentum over Peters–Mathews | Work over the waves' energy, less 1 | Torque over the waves' angular momentum, less 1 | Potential over Burke–Thorne |
| --- | --- | --- | --- | --- | --- | --- |
| circle | 0.002 | 0.999157 | 0.999157 | $3.3\times10^{-4}$ | $3.3\times10^{-4}$ | 0.999482 |
| $e = 0.6$ | 0.002 | 0.997741 | 0.998128 | $6.9\times10^{-4}$ | $6.0\times10^{-4}$ | 0.997120 |
| $e = 0.6$ | 0.001 | 0.998862 | 0.999057 | $3.5\times10^{-4}$ | $3.0\times10^{-4}$ | 0.998554 |
| PSR B1913+16 | $2.1\times10^{-6}$ | 0.999997 | 0.999997 | $1\times10^{-6}$ | $1\times10^{-6}$ | 0.999997 |

(The orbits at 0.002 and 0.001 are two 1.4-solar-mass bodies. The pulsar's masses are 1.438 and 1.390 solar masses.
The waves are taken from $\ell = 0$ and 2. The potential column is the best single multiple through the orbit.)

- **Energy and angular momentum balance at the leading order, on an ellipse.** For the pulsar, the field at the bodies
  removes what the waves carry off to $10^{-6}$. The waves match Peters and Mathews to $3\times10^{-6}$.
- **What is left halves with $GM/c^2a$.** At $e = 0.6$, every gap halves between 0.002 and 0.001. These gaps are the
  Newtonian source's size against the wavelength, which grows with the harmonic, so they are larger than on the circle.
  They belong to the next order, which the source does not yet keep.
- **Each part matches its formula** for the pulsar to $1.4\times10^{-6}$ ($a$), $2\times10^{-7}$ ($b$) and
  $9\times10^{-7}$ ($d$), as root mean squares through the orbit. At $e = 0.6$ and $GM/c^2a = 0.002$ they match to
  $1.2\times10^{-3}$, $1.8\times10^{-4}$ and $7\times10^{-4}$. The potential adds the three parts with weights
  $+\tfrac16$, $-\tfrac53$ and $+\tfrac52$, which magnify their errors, so it is off by $3\times10^{-3}$.

**The orbit.** Both bodies are moved by the model's motion, EIH: `binary_through_flow.py` stepped a binary through the
flow and found EIH. Each body is pulled by the field's potential at itself. `binary_inspiral.py` argues this from
Bernoulli's equation: it holds for the J = 0 flow, so a body moving with its space feels $-\nabla\Phi$ where it is,
whatever the masses. The bodies are not stepped through the flow one by one here. For the pulsar the reaction is
$10^{-12}$ of the orbit's energy per orbit, far below what that method can resolve.

The orbit starts at the ellipse's periastron, with the speed that brings it to the ellipse's apastron. The field
follows it: the field's time is stretched to the EIH orbit's period, and the field turns with the orbit's periastron
($0.059$ rad an orbit at $GM/c^2a = 0.002$). The work and torque are averaged over one orbit and compared with
Peters–Mathews for the ellipse.

| Orbit | Work over Peters–Mathews | Torque over Peters–Mathews | Burke–Thorne from the orbit's own state (`binary_inspiral.py`): work, torque |
| --- | --- | --- | --- |
| circle, 0.002 | 0.996729 | 0.999518 | 0.983445, 0.986197 |
| $e = 0.6$, 0.002 | 0.994274 | 0.999809 | 0.971147, 0.979782 |
| $e = 0.6$, 0.001 | 0.997428 | 1.000190 | 0.985327, 0.989768 |
| pulsar | 0.999994 | 1.000000 | 0.999968, 0.999979 |

- **The gaps halve with $GM/c^2a$.** They come from EIH's velocities, which are not Newton's at first post-Newtonian
  order.
- **The field's pull is closer to Peters–Mathews than Burke–Thorne's along the same orbit.** The field is the
  ellipse's own field, whereas Burke–Thorne is formed from EIH's state.
- **The step has converged.** At half the steps an orbit, the results agree to $10^{-6}$.

**The pulsar.** The period's rate is $dP/dt = -\tfrac32 (P/E)\,dE/dt$, with the EIH orbit's own period of 27907.242 s.
- From the field it is $-2.40211\times10^{-12}$, which is **1.000019 of GR's** (Peters–Mathews for this orbit,
  $-2.40206\times10^{-12}$).
- Burke–Thorne along the same orbit gives $-2.40205\times10^{-12}$.
- The observed rate is $0.9983 \pm 0.0016$ of GR's (Weisberg and Huang 2016), so the field's rate agrees with it as
  GR's does.
- The website quotes $-2.40225\times10^{-12}$ from `binary_inspiral.py`. That is GR's rate for that study's orbit,
  whose period differs slightly because it starts with Newton's speed.

**Convergence.**
- **The source's numerical settings.** With a radial step of $0.003a$ (in place of $0.004a$), 192 samples and 56
  harmonics, every balance, flux and orbit figure is the same to six figures.
  - The only change is in the parts' root mean square for the pulsar. The highest harmonics ($n > 40$) are $10^{-7}$
    of the peak and are lost in rounding, and the potential's $n^5$ weighting makes their noise show. They do no work.
- **Smearing.** The two Richardson pairs (W = 0.1 and 0.05, then 0.05 and 0.025) differ by $8\times10^{-4}$ in the
  pulsar's work, with the finer pair within $3\times10^{-6}$ of Peters–Mathews. The finer pair is quoted.

**Not done.**
- **The standing wave's next term, and the source beyond Newton.** Both belong to the waves' next order.
- **The shrinking orbit over many orbits.** The field is read for the starting ellipse.
- **Stepping each body through the flow with the reaction in it.** As explained above, that method cannot resolve a
  reaction of $10^{-12}$ an orbit.

## The waves' next order: a design

This section plans the last row of the checks table, the waves' first order beyond Newton. That row's target was
written wrongly. $743/336 + 11\eta/4$ is the coefficient in the rate at which $x$ grows, $dx/dt$, which mixes the flux
with the orbit's energy. The flux itself, for a circle, is

$$
\frac{F}{F_N} = 1 + \Big(-\frac{1247}{336} - \frac{35}{12}\nu\Big)x + 4\pi x^{3/2} + \dots,\qquad
F_N = \frac{32}{5}\frac{c^5}{G}\nu^2x^5,
$$

with $x = (GM\Omega/c^3)^{2/3}$ and $\nu = \mu/M$. On a circle each harmonic $n\Omega$ of the wave is its own part of
the flux, and GR splits the $x$ term among them:

| Harmonic | What makes it | Its share of the $x$ term | Needs |
| --- | --- | --- | --- |
| $n = 1$ | the current quadrupole and the mass octupole's $m = 1$ | $(1 - 4\nu)\,\tfrac{1}{36} + (1 - 4\nu)\,\tfrac{1}{8064} = (1 - 4\nu)\tfrac{25}{896}$ | Newton's source and orbit |
| $n = 3$ | the mass octupole's $m = 3$ | $(1 - 4\nu)\,\tfrac{1215}{896}$ | Newton's source and orbit |
| $n = 2$ | the mass quadrupole at the first order beyond Newton | $-\tfrac{107}{21} + \tfrac{55}{21}\nu$ | the source and the orbit beyond Newton |
| $n = 2$, at $x^{3/2}$ | the tail: the wave scattered by the binary's own mass on the way out | $4\pi$ | the wave's equation on the mass's field |

The three rows add up to GR's $-1247/336 - 35\nu/12$. A check in the scratch folder confirmed that from the
multipoles, with the octupole's flux $(G/189c^7)\langle I^{(4)2}_{ijk}\rangle$ and the current quadrupole's
$(16G/45c^7)\langle J^{(3)2}_{ij}\rangle$.

The three parts are three steps, each a check of something different.

1. **$n = 1$ and $n = 3$: the field's own multipoles.** These need nothing beyond what the field already carries: the
   Newtonian source, retarded across the orbit. They vanish for equal masses, which is why no run so far has seen
   them. With unequal masses the grid must give $25/896$ and $1215/896$ of $(1 - 4\nu)x F_N$ in its $n = 1$ and $n = 3$
   waves. Any gap must shrink as $x$. This checks that the grid carries the odd modes ($m = \pm1, \pm3$ in the trace
   parts, and $H$ at $m = 1, -1, 3, 5$), and that the cross stress has the right size there. The field stress is half
   of the leading wave, so it should be a large part of these too.
2. **$n = 2$: the source beyond Newton.** Two pieces.
   - **The orbit.** EIH's circle in place of Newton's.
   - **The source.** GR's harmonic-form source to the next order. With the field's conservation law, the mass
     quadrupole needs $\tau^{00} + \tau^{ii}$ to that order. That is the bodies' kinetic and potential energy, and the
     field's own energy. The field's energy is a product of the field with itself. The natural way to carry it is
     the field's own: solve once, form the product from the carried Newtonian field on the grid, and solve again with
     it in the source (the second post-Minkowskian iteration). That is the model's own second-order terms in the source.
     The test is then whether the flow's field, carried this way, gives GR's $-107/21 + 55\nu/21$. This is the step
     where the model could part from GR.
3. **The tail.** The wave crosses the binary's own field on the way out. At the first order in $GM$ the wave's
   equation for each harmonic becomes $u'' - \ell(\ell+1)u/r^2 + k^2(1 + 4GM/c^2r)u = \dots$, whose outgoing wave is a
   Coulomb wave. The flux grows by $1 + \pi\cdot 2GM\omega/c^3$, which is $1 + 4\pi x^{3/2}$ at $\omega = 2\Omega$.
   In the model the wave crosses the flowing space of the mass. The question is whether the flow's background, with
   its shift, gives the same factor. The far reading needs the Coulomb wave at the edge in place of $h_\ell$.

**Order.** Step 1 first, because it is linear and cheap: the harmonic-by-harmonic solver of the fourth experiment with
more modes. Then the tail, which changes only the wave's equation. Then step 2, which is the real work.

## The fifth experiment: the next order's odd harmonics

Built as `studies/wave_field_next.py`, step 1 of the design above. The run is
`logs/modelChecks/waveFieldNext_2026-12-14_08-17-37/`, with the output in `notes/review/scratch/wave_field_next.txt`.
The convergence runs, made before the correction below, have their output in
`notes/review/scratch/wave_field_next_converge.txt`.

**What was run.**
- **The orbits.** Circles on Newton's orbit, with unequal masses: 1.4 and 0.35 solar masses ($q = 1/4$,
  $1 - 4\nu = 0.36$) at $x = 0.004$, 0.002 and 0.001, and 1.4 and 0.14 ($q = 1/10$) at 0.002. An equal-mass pair is
  the control.
- **What is carried.** $H$, $Q$, $P$ and $Z$ in every $(\ell, m)$ with $\ell \le 5$. On a circle the source turns
  rigidly, so one moment gives every harmonic: a scalar's mode $m$ is the harmonic $n = -m$, $H$'s is $n = 2 - m$, and
  $Q$'s is $n = 1 - m$.
- **The grid.** The fourth experiment's grid, one harmonic at a time, with the outgoing wave exact at the edge. It
  matches the exact outgoing solution to $3\times10^{-8}$ or better. Point bodies come from Richardson's rule on the
  field.

**A correction (December 14).** The study first carried only $H$, $P$ and $Z$. It left out
$Q = \psi^{xz} + i\psi^{yz}$, which the field's cross stress has off the orbit's plane (the bodies' momentum flux has
none). Without $Q$, the $n = 1$ wave was $1.0064$, $1.0047$ and $1.0034$ of GR's share at $x = 0.004$, 0.002 and
0.001, a gap of $0.11\sqrt x$, and this note put that gap down to the source's reach. Step W7 of
`notes/second-order-waves.md` found the cause while reading the hexadecapole, whose $m = 2$ part needs $Q$. The study
now carries $Q$ too, and the figures below are from the rerun, `logs/modelChecks/waveFieldNext_2026-12-14_08-17-37/`.
The conclusions are unchanged: both odd harmonics go to GR's share as $x \to 0$.

**The source must reach past a wavelength.** The cross stress's part at the orbit's frequency falls off only as
$r^{-5}$, so its moment converges only as $1/R$. With the source cut at $30a$, as before, it was $5\times10^{-3}$ too
strong at every $x$. It has to reach past a wavelength (199 $a$ at $x = 0.001$), where retardation ends it by
oscillation. The runs use $240a$. With $Q$ carried, reaches of $120a$ and $480a$ change nothing at the digits shown.

**The odd harmonics against GR's share.** Each is the grid's power over GR's share of the $x$ term, $(1 - 4\nu)\,x\,F_N$
times $25/896$ for $n = 1$ and $1215/896$ for $n = 3$.

| Masses | $x$ | $n = 1$ | $n = 3$ | $n = 2$'s $x$ term (Newtonian source) | GR's $n = 2$ $x$ term |
| --- | --- | --- | --- | --- | --- |
| 1.4 + 0.35 | 0.004 | 0.999425 | 0.994042 | $-0.717$ | $-4.676$ |
| 1.4 + 0.35 | 0.002 | 0.999713 | 0.997002 | $-0.721$ | $-4.676$ |
| 1.4 + 0.35 | 0.001 | 0.999856 | 0.998495 | $-0.723$ | $-4.676$ |
| 1.4 + 0.14 | 0.002 | 0.999648 | 0.996540 | $-0.897$ | $-4.879$ |
| 1.4 + 1.4 | 0.002 | none ($10^{-36}$) | none | $-0.515$ | $-4.440$ |

- **$n = 3$ is GR's share.** What is left is $-1.48x$, to within $5\times10^{-6}$, with $-3\times10^{-5}$ at
  $x = 0$. It is the octupole wave's own next order.
- **$n = 1$ is GR's share.** What is left is $-0.144x$, to within $2\times10^{-8}$, with $-8\times10^{-8}$ at
  $x = 0$. There is no $\sqrt x$ term.
- **The mass ratio enters as $1 - 4\nu$.** At $x = 0.002$, the two mass ratios' $n = 1$ waves agree to
  $7\times10^{-5}$ of the share.
- **$n = 2$ needs the source beyond Newton.** With Newton's source, $n = 2$'s $x$ term is $-0.52$ to $-0.90$, against
  GR's $-4.44$ to $-4.88$. The difference is step 2's work: the EIH orbit, the bodies' energy, and the field's own
  energy in the source. ($Q$ moves this term by about $-0.1$; without it the term was $-0.42$ to $-0.81$.)

**Convergence.** The convergence runs were made before $Q$ was added. Each of the following left every figure the
same to six figures:
- a radial step of $0.003a$ in place of $0.004a$;
- $\ell \le 6$ in place of $\le 5$;
- rings of $160\times320$ in place of $128\times256$;
- the two smearing pairs. The finer pair is quoted.

With $Q$, the two smearing pairs still agree to six figures, and the grid matches the exact outgoing solution to
$2\times10^{-8}$.

**What it shows.** The field carries, from Newton's source alone, the part of GR's next order that belongs to the odd
harmonics. That is $(1 - 4\nu)(1395/1008)x$ of the flux, and it vanishes for equal masses. The rest of GR's
$-1247/336 - 35\nu/12$ is the $n = 2$ wave's $-107/21 + 55\nu/21$, which needs the source beyond Newton.

**Next.** The tail (step 3) is next, since it changes only the wave's equation. Then the source beyond Newton
(step 2).

## The sixth experiment: the tail

Built as `studies/wave_field_tail.py`, step 3 of the design above. The run is
`logs/modelChecks/waveFieldTail_2026-12-14_08-01-14/`, with the output in `notes/review/scratch/wave_field_tail.txt`.
It was rerun on December 14, when the fifth experiment's grid gained $Q$ (above): every figure below is the same to
the digits shown. The first run was `logs/modelChecks/waveFieldTail_2026-12-12_12-46-57/`. The convergence runs are
the three after that one, with their output in `notes/review/scratch/wave_field_tail_converge.txt`.

**What the tail is.** On its way out, the wave crosses the binary's own field and is scattered by it. At the first
order in $GM$ the outgoing wave is a Coulomb wave. Its power is larger than a flat wave's by
$e^{\pi\epsilon}|\Gamma(\ell+1-i\epsilon)|^2/\ell!^2 \approx 1 + \pi\epsilon$, where $\epsilon = 2GM\omega/c^3$. At
$\omega = 2\Omega$ that is GR's $4\pi x^{3/2}$. It is the first term in the flux that the near zone does not set.

**Four backgrounds.** The binary's $n = 2$ wave, with its source as in the fifth experiment, is carried out through
four different spaces. A new engine function, `harmonicFieldOn`, takes the radial equation's coefficients and the
outgoing wave at the edge, and solves the banded system, so the edge can be 200 radians of phase out.
1. **Flat space**, as every run so far.
2. **GR's harmonic form**, with $k^2(1 + 2r_s/r)$ in place of $k^2$. This is the reference.
3. **The model's flowing space.** Space is flat, and flows in at $w = \sqrt{2GM/r}$ (Painlevé and Gullstrand's form).
   The wave obeys the scalar wave equation of that space:
   $$(1-\beta^2)u'' - (\beta^2)'u' + \Big[k^2 - \frac{\ell(\ell+1)}{r^2} + \frac{(\beta^2)'}{r}\Big]u + 2ik\beta\,u' +
   ik\beta'\,u = -4\pi r\sigma,\qquad \beta = w/c.$$
   Everything the mass does to the wave here, it does through the flow.
4. **The control.** The flow without its two terms in $ik$: the space's stretch, without the wave being carried along.

The mass is spread as Plummer's sphere of radius $a$, so the centre stays regular. At the edge each background's
outgoing wave is imposed. For the flow that includes a phase $e^{-2ik\sqrt{r_sr}}$, because the flow's clocks run
ahead of the static ones by $2\sqrt{r_sr}/c$. This is the sign that leaves the answer unchanged when the edge moves.

**Reading the tail.** The near zone also changes the power, by the first order beyond Newton (order $x$). That belongs
with the source (step 2) and depends on the coordinates. Only the far scattering gives $x^{3/2}$. So the power on
each background over the flat power, less 1, is fitted as $c_1x + c_{3/2}x^{3/2} + c_2x^2 + c_{5/2}x^{5/2}$ over
$x$ from 0.004 to 0.00025.

| Background | $c_{3/2}$ over GR's $4\pi$ | $c_1$ |
| --- | --- | --- |
| GR's harmonic form | 0.9977 (0.9985 with the edge twice as far) | $+0.0001$ |
| The model's flowing space | **0.9992** | $+0.0001$ |
| The control: stretch without carrying | 0.5014 | $-0.0001$ |

- **The flow carries GR's tail.** Its $x^{3/2}$ term is $4\pi$ to $8\times10^{-4}$.
- **Half of the tail comes from the wave being carried.** Without the flow's carrying terms it falls to half.
- **No order-$x$ term.** In the TT power the near zone adds nothing at order $x$, in either form. A toy run on a single
  mode did show a near-zone $r_s/a$ term for the flow, $-1.52r_s$ per unit of the source's size. The TT combination
  cancels it.
- **Each $x$ point over $4\pi x^{3/2}$** is 0.81 to 0.95 for the flow. The approach to 1 goes as $\sqrt x$: the
  $x^2$ term.
- **The fits are good.** With four terms each misses by under $10^{-6}$ of the largest point. With three, the tail
  comes out at 0.97 to 0.98, because the $x^{5/2}$ term is then left out.

**Convergence.** With the edge twice as far out ($kr = 400$), the finer smearing pair (0.05 and 0.025), or a radial
step of $0.003a$, the flow's $c_{3/2}$ is 0.9992 each time. The harmonic form's moves to 0.9985 with the edge further
out, because its edge condition keeps only the Coulomb wave's logarithmic phase. The banded solver matches the dense
one to $10^{-13}$, and the flat-space solver exactly.

**What it shows.** The tail is the first part of the waves' flux beyond the near zone. The model's flowing space gives
it, with the right size, from the flow alone: half from stretching the wave, half from carrying it.

**Left of the waves' next order.** Step 2, the $n = 2$ wave's $-107/21 + 55\nu/21$, needs the source beyond Newton.

## The seventh experiment: the main wave to the first order beyond Newton

Built as `studies/wave_field_pn.py`, step 2 of the design above. The run is
`logs/modelChecks/waveFieldPN_2026-12-12_13-40-20/`, with the output in `notes/review/scratch/wave_field_pn.txt`. The
convergence runs are the three after it, with their output in `notes/review/scratch/wave_field_pn_converge.txt`.

**A correction to the design.** The design said this step was where the model could part from GR, and that it would
need the field's own energy, formed from the carried field. Neither holds at this order.
- **The field's energy is not needed.** Blanchet and Damour's form of the radiating mass quadrupole needs only the
  bodies at this order:
  $$I_{ij} = \int \hat x_{ij}\,\sigma + \frac{1}{14c^2}\frac{d^2}{dt^2}\int r^2\hat x_{ij}\,\sigma -
  \frac{20}{21c^2}\frac{d}{dt}\int \hat x_{ijk}\,\sigma_k,$$
  with $\sigma = (T^{00} + T^{ii})/c^2$ and $\sigma_i = T^{0i}/c$. The field's own energy and stress enter only at
  the order after.
- **The model cannot part from GR here.** At this order the source needs only the near zone's metric to the first
  order beyond Newton, and EIH's motion. The model has both, and they are GR's.
- **What the model adds of its own** is the far zone: the tail, which the sixth experiment checked. Where the model's
  space differs from GR's is its trace-free part, which is zero in the model's near zone. That shows only at the
  order after this.

So this step fixes the model's flux at this order, and with it the inspiral's phasing, rather than testing the model
against GR.

**GR's term in four parts.** For two bodies, $\sigma$ is each body's mass times
$1 + \tfrac32 v^2/c^2 - Gm_{\rm other}/(rc^2)$, and the bodies are on EIH's circle,
$\Omega^2 = (GM/r^3)[1 - (3 - \nu)GM/c^2r]$, in harmonic coordinates. GR's $x$ term splits exactly:

| Part | What it is | Its share of the $x$ term |
| --- | --- | --- |
| the orbit | $r$ for a given $\Omega$, EIH's rather than Newton's | $-4 + \tfrac43\nu$ |
| the energies | the bodies' kinetic and potential energy in $\sigma$ | $1 - 5\nu$ |
| the retardation | the first correction term: the source's size against the wavelength | $-\tfrac47(1 - 3\nu)$ |
| the momentum | the last term | $-\tfrac{32}{21}(1 - 3\nu)$ |
| sum | | $-\tfrac{107}{21} + \tfrac{55}{21}\nu$ |

**On the grid.**
- **$\sigma$ is carried as a field** by its wave equation, one harmonic at a time, with the bodies smeared and point
  bodies from Richardson's rule. Its $\ell = 2$, $n = 2$ wave is read far away.
- **The retardation term is the grid's own.** The wave equation weights $\sigma$'s $\ell = 2$ part by
  $j_2(kr) = \tfrac{(kr)^2}{15}[1 - \tfrac{(kr)^2}{14} + \dots]$, and that weighting is the first two terms of
  $I_{ij}$. Nothing is put in.
- **The momentum term is taken from the bodies directly.** At this order it needs no retardation.
- **Each part is measured on its own** at $x = 0.004$, 0.002 and 0.001, then extrapolated to $x = 0$.

| $\nu$ | the orbit | the energies | the retardation | the momentum | the sum | GR's |
| --- | --- | --- | --- | --- | --- | --- |
| 0.25 | $-3.66666$ | $-0.25001$ | $-0.14286$ | $-0.38095$ | $-4.44047$ | $-4.44048$ |
| 0.16 | $-3.78666$ | $+0.19999$ | $-0.29714$ | $-0.79238$ | $-4.67619$ | $-4.67619$ |
| 0.083 | $-3.88979$ | $+0.58676$ | $-0.42976$ | $-1.14600$ | $-4.87879$ | $-4.87879$ |

- **Every part matches its own formula** to $2\times10^{-5}$, and the sum matches GR's to $10^{-6}$ of itself.
- **What is left at each $x$ goes as $x$.** It is the order after.
- **The grid matches the exact outgoing solution** for the same $\sigma$ to $2\times10^{-10}$.
- **Convergence.** With a radial step of $0.003a$, the finer smearing pair, or finer rings, every figure is the same to
  six figures.

**The waves' next order, all together.** For a circle the flux beyond Newton is now carried in three pieces:
- **$n = 1$ and $n = 3$**, from Newton's source on the field (the fifth experiment):
  $(1 - 4\nu)\tfrac{1395}{1008}x$;
- **$n = 2$**, from the bodies' $\sigma$ on the field and EIH's orbit (this experiment):
  $(-\tfrac{107}{21} + \tfrac{55}{21}\nu)x$;
- **the tail**, from the model's flowing space (the sixth experiment): $4\pi x^{3/2}$.

Together these are GR's $1 + (-\tfrac{1247}{336} - \tfrac{35}{12}\nu)x + 4\pi x^{3/2}$.

**What it means for the model's inspiral.** `binary_inspiral.py` drains the orbit at the quadrupole formula's rate.
With these fluxes and EIH's binding energy, the model's $dx/dt$ would carry GR's
$1 - (\tfrac{743}{336} + \tfrac{11}{4}\nu)x + 4\pi x^{3/2}$, in place of its present $1 + (2 - 2\nu)x$. That is not
built yet.

**The order after.** At $x^2$, the field's own energy and stress enter the source, along with the trace-free part of
the near zone's space. That part is zero in the model's space as it stands. This is the first order at which the
model, as it stands, could differ from GR.

## The eighth experiment: the model's inspiral with the carried waves

Built as `studies/wave_field_chirp.py`. The run is `logs/modelChecks/waveFieldChirp_2026-12-12_14-11-33/`, with the
output in `notes/review/scratch/wave_field_chirp.txt`.

**What was run.** The binary moves by the model's motion (EIH). It is drained of its EIH energy at the flux the wave
field carries:
$$F = F_N\,[1 + c_1x + c_{3/2}x^{3/2}].$$
- **$c_1$** is the $n = 2$ wave's term, carried from the bodies' $\sigma$ (the seventh experiment), plus the odd
  harmonics' $(1 - 4\nu)\tfrac{1395}{1008}$ (the fifth).
- **$c_{3/2}$** is the tail from the flowing space (the sixth): 0.9992 of $4\pi$.

The drain is a balance, as in the second experiment. An acceleration
$-F\,\nabla_vE/|\nabla_vE|^2$ makes $dE/dt = -F$ exactly. A local reaction at this order, the field's standing part
to its next term with the source beyond Newton, is not built. On a circle the rate depends only on the flux and on the
orbit's energy, so the balance gives the same rate.

**The rate.** Circular orbits at $x$ from 0.0005 to 0.01, 40 orbits each, less a control without the drain. Each
column is $x$'s rate over Peters', less 1, over $x$.

| $\nu$ | $x$ | the carried waves | the model as it stands | GR, to $x^{3/2}$ |
| --- | --- | --- | --- | --- |
| 0.25 | 0.0005 | $-2.626$ | $+1.485$ | $-2.618$ |
| 0.25 | 0.001 | $-2.517$ | $+1.472$ | $-2.501$ |
| 0.25 | 0.002 | $-2.361$ | $+1.449$ | $-2.337$ |
| 0.25 | 0.01 | $-1.663$ | $+1.326$ | $-1.640$ |
| 0.16 | 0.001 | $-2.265$ | $+1.654$ | $-2.254$ |

- **The $x$ term is GR's.** It is fitted from $x \le 0.002$, after taking away the carried tail. For the carried
  waves it is $-2.9026$ at $\nu = 0.25$, against GR's $-(743/336 + 11\nu/4) = -2.8988$, and $-2.6550$ at
  $\nu = 0.16$, against $-2.6513$. The model as it stands gives $+1.4967$ and $+1.6767$, against the $2 - 2\nu$ that
  `binary_inspiral.py` derived. So the harness reproduces the known answer, and the carried waves turn the model's
  $+1.5x$ into GR's $-2.9x$.
- **The tail is in the rate too.** GR's column includes $4\pi x^{3/2}$, and the carried waves follow it: at
  $x = 0.01$ the tail is $+1.26$ of the column.
- **What is left goes as $x^2$.** It is the order after. EIH's equations keep their energy only to the first order
  beyond Newton, so even the expectation $-F/(dE/dx)$ on EIH's exact circles departs from the run at order $x^2$.
- **The steps.** At half the steps the rates change by $2\times10^{-8}$.

**A harness problem, found and fixed.** `binary_inspiral.py` starts its orbits from EIH's circular relation truncated
at the first order, so they begin eccentric by order $x^2$. It also averages $x$ over Newton's period rather than the
orbit's own. The wobble then shows as a drift in $x$ of $10^{-4}$ to $10^{-3}$ of Peters' rate, in the control as
well. Started from EIH's exact circle and averaged over its own period, the control drifts by $10^{-7}$. The published
"$1 + 1.5x$" is unaffected: the fixed harness gives $+1.4967$.

**The chirp.** Equal masses, from $x = 0.005$ to 0.02, about 11,000 orbits:

| Inspiral | Orbits |
| --- | --- |
| the model with the carried waves | 11052.4 |
| GR to this order, TaylorT4 | 11048.4 |
| GR to this order, TaylorT1 | 11050.3 |
| the model as it stands | 10794.4 |
| Peters' leading order alone | 10902.3 |

- **The carried waves follow GR's phasing** to 2 to 4 orbits in 11,000. GR's own two forms at this order differ by 2,
  which is the order after.
- **The model as it stands falls 254 orbits short** of GR, and 108 short of even the leading order alone, because its
  $x$ term has the wrong sign.
- **The steps.** At half the steps (250 an orbit) the counts change by 0.3 orbits.

**What it shows.** With the waves it now carries, the model's inspiral has GR's rate and phasing to the first order
beyond Newton and the tail. That closes the open item "The waves' next order" in Part 5. On a circle, though, the
inspiral is driven by the flux as a balance, not by a local reaction at this order.

**Not done.**
- **A local reaction at this order.** That needs the standing wave's next term, read with the source beyond Newton.
- **Eccentric orbits at this order.**
- **The website.** Part 5's "What is left" and its scorecard still quote $1 + 1.5x$ as the model's rate.
