# Carrying space's trace-free part as a field: a design note

December 2026. This is a working note, not a website page. It proposes how the model could carry the trace-free part of
space's evolution as a field on a grid, instead of putting general relativity's quadrupole physics in by formula. It
covers the field's equation, the grid, the boundaries that let waves leave, the checks, and the smallest first
experiment. Nothing here has been built yet.

## Where things stand

Today the model's space is built from the constraints, at the first order beyond Newton. That space is conformally flat
at that order, so its trace-free part is zero. Waves enter in two ways, both put in:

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

How many $m$ are needed:
- For equal masses, the quadrupole wave is $m = 2$, and $m = 0$ carries its non-radiating part.
- For unequal masses, the next order (the mass octupole and the current quadrupole) adds $m = 1$ and $m = 3$.
- $m = 4$ enters only at the order after that.

So two grids reach the leading order, and four reach the waves' next order. That next order is the open item in Part
5 ("What is left").

### 2. What is carried

The TT projection is not local in space, so a grid cannot carry $h^{TT}$ directly. The standard way round this is the
right one here. In harmonic gauge, each Cartesian component of the trace-reversed perturbation $\bar h_{ij}$ obeys a
scalar wave equation with source $\tau_{ij}$. The grid carries those components, and the TT part is taken only where
it is read. Far away that is algebraic: project across the direction $\mathbf n$ and remove the trace.

For a binary in the plane $z = 0$, reflection in that plane makes $\bar h_{xz}$ and $\bar h_{yz}$ zero. That leaves
$\bar h_{xx}$, $\bar h_{xy}$, $\bar h_{yy}$ and $\bar h_{zz}$. It is simpler to carry the combinations
$H = \bar h_{xx} - \bar h_{yy} + 2i\bar h_{xy}$, $\bar h_{xx} + \bar h_{yy}$ and $\bar h_{zz}$, because a binary turning
at $\Omega$ puts $H$ mostly in $m = 2$ and the others mostly in $m = 0$. Each grid point carries the field and its rate,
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
  $(-1)^m$.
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

**One grid ($m = 2$), one component ($H$), flat space, a Newtonian circular binary on a given path, no reaction.**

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
