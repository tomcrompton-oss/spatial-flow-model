# Models

Each model in the documentation, the Python that runs it, and the parameters it needs. The classes are described on
[The Simulator](simulator.md). Every example assumes these imports, and bodies made as `Body(mass, x, y, ...)`:

```python
from engine.flow import Body, Particle, NewtonianCalculator, SpecialFlowCalculator
from engine.kerr import KerrFlowCalculator
from engine.metric import MetricCalculator, FlowSpacetime, PostNewtonian
from engine.constants import G, MS, ME, AU, C
```

A flow calculator moves particles itself. A spacetime is moved through by `MetricCalculator(spacetime)`.

## Part 1: one body

| Model | Python | Parameters | Used in |
| --- | --- | --- | --- |
| Newton's gravity | `NewtonianCalculator(bodies)` | the bodies | [Newtonian](../part1/mechanics/newtonian.md), the four tests |
| 1.2 The flow model: space flowing in at the escape speed | `SpecialFlowCalculator(bodies)` | `order=2`, `step='momentum'` (the defaults) | [the four tests](../part1/tests/index.md), [Black Holes](../part1/black-holes.md), [Part 6](../part6/index.md) |
| A white hole: space flowing out | `SpecialFlowCalculator([Body(M, black=False)])` | `black=False` on the body | [White Holes](../part1/white-holes.md) |
| 1.3 A rotating black hole: the river model | `KerrFlowCalculator([Body(M, spin=a)])` | `spin`, $a/M$ from −1 to 1 (positive anticlockwise); `twist=1.0` (0 leaves the twist out) | [Rotating Black Holes](../part1/rotating-black-holes.md) |
| General relativity, exact | `engine/exact.py`: `grDeflectionExact`, `grPrecessionExact`, `grRayExact`, `shapiroDelay` | the body and the path | the four tests |

```python
calc = SpecialFlowCalculator([Body(MS)])                    #the Sun at the origin
hole = KerrFlowCalculator([Body(10*MS, spin=0.9)])          #a hole spinning at a = 0.9 M
```

The older steps are kept for comparison: `SpecialFlowCalculator(bodies, order=1)` is the first-order step, and
`order=2, step='velocity'` the second-order velocity step.

## Part 2: bodies at rest

| Model | Python | Parameters | Used in |
| --- | --- | --- | --- |
| 2.A Added flows | `SpecialFlowCalculator(bodies, 2, combine='vectors')` | | [The Two Body Problem](../part2/two-body-problem.md), the scorecard |
| 2.B Flow along $g$ | `SpecialFlowCalculator(bodies, 2, direction='g')` | | the scorecard |
| 2.1 The potential flow | `SpecialFlowCalculator(bodies, 2)` | `direction`: `'eikonal-exact'` (the default for two bodies) or `'eikonal'` (tables of paths, the default for more) | [Potential Flow](../part2/potential-flow.md), [Multiple Bodies](../part2/multiple-bodies.md) |
| The hollow sphere's four flows | `ShellFlow(option, smooth)` in `studies/hollow_sphere.py` | `option`: `'A'`–`'D'`, the flow's direction in each half; `smooth=False` for the boundary rule | [Hollow Sphere](../part2/hollow-sphere.md) |
| 2.2 Curved space: the potential flow, space curved | `MetricCalculator(FlowSpacetime(flow, transverse='flow'))` | `transverse`: `'flow'`, stretched across the flow by $u^2/c^2$; `True`, by $2\Phi/c^2$ (the same for the potential flow) | [Curved Space](../part2/curved-space.md) |
| 2.3 The flow corrected | `MetricCalculator(CorrectedFlow(flow, chis))` from `engine/corrected.py` | `chis`: the correction for each body's flow, from `correction(bodies, inner, outer, cache=folder)` (two bodies at rest; `inner` and `outer` are the nearest and furthest distances needed) | [The Flow Corrected](../part2/corrected-flow.md) |
| General relativity, first post-Newtonian | `MetricCalculator(PostNewtonian(bodies))` | the bodies (they may move on given paths) | the reference for Parts 2 and 3 |

```python
sun_earth = [Body(MS, -AU, 0.0), Body(ME)]
flow = SpecialFlowCalculator(sun_earth, 2)                       #the potential flow
curved = MetricCalculator(FlowSpacetime(flow, transverse='flow'))  #with space curved across it
gr = MetricCalculator(PostNewtonian(sun_earth))                  #general relativity, to compare
```

The hollow sphere with space curved is `studies/hollow_sphere_curved.py`'s own `Shell(option, curved)`, a
`Spacetime`, run by `MetricCalculator`.

`FlowSpacetime` also takes `share` and `curve`, $\lambda$ and $\kappa$: $\lambda$ of gravity moved into the clocks,
and space curved equally in every direction by $2\kappa\Phi/c^2$. With both at 1 it is general relativity's
post-Newtonian metric. The studies tried these and the pages don't use them.

## Part 3: bodies on given paths

| Model | Python | Parameters | Used in |
| --- | --- | --- | --- |
| 3.A Carried pattern | `SpecialFlowCalculator(bodies, 2, carried=False)` | each moving body's `velocity=(vx, vy)` | [Carrying the Flow](../part3/carrying-the-flow.md) |
| 3.1 Carried space | `SpecialFlowCalculator(bodies, 2, carried=True)` | as above | [Carrying the Flow](../part3/carrying-the-flow.md) |
| 3.B The turning flow | `SpecialFlowCalculator(bodies, 2, combine='turning')` | two bodies, each with `circling=Ω`; `calc.jacobi`, the paths' constant (by default chosen for the lighter body) | [Carrying the Flow](../part3/carrying-the-flow.md), [Turning Flow](../rabbit-holes/turning-flow.md) |
| 3.C The turning flow, space curved | `MetricCalculator(FlowSpacetime(flow, transverse='source'))` | `'source'`: stretched by the flow relative to the body it belongs to | [Turning Flow, Curved](../rabbit-holes/turning-flow-curved.md), [One Potential](../part3/one-potential.md) |
| 3.2 One potential, space curved | `flow.jacobi = 0.0`, then `MetricCalculator(FlowSpacetime(flow, transverse='constraint'))` | `'constraint'`: space from Einstein's constraint, $(2\Phi\,\delta - \mathbf u\mathbf u)/c^2$ | [One Potential](../part3/one-potential.md): light |
| 3.3 One potential, with its first post-Newtonian corrections | `MetricCalculator(FreeFallTurning(bodies, lapse=False, chi=1, jacobi=0.0))` from `engine/carried.py` | `lapse=False`: clocks slowed only by their speed through space; `chi=1`: the number of the body round which the flow's correction is applied, so that clocks there are slowed only by their speed through space. Here it is body 1, the Earth. The correction is worked out for two bodies on circles. | [One Potential](../part3/one-potential.md): the Moon |

```python
V = 29780.0                                                       #the Earth's orbital speed
moving = SpecialFlowCalculator([Body(ME, velocity=(0.0, V))], 2, carried=True)

W = (G*(MS + ME)/AU**3)**0.5                                      #once a year
mu = ME/(MS + ME)
pair = [Body(MS, -mu*AU, 0.0, circling=W), Body(ME, (1 - mu)*AU, 0.0, circling=W)]
turning = SpecialFlowCalculator(pair, 2, combine='turning')       #the constant chosen for the Earth
one = SpecialFlowCalculator(pair, 2, combine='turning')
one.jacobi = 0.0                                                  #one potential
light = MetricCalculator(FlowSpacetime(one, transverse='constraint'))
```

The `combine='turning'` flow is only for two bodies going round their centre of mass on circles, both with the same
`circling`. The potential flow, which is `combine='squares'` with more than one body, is only for bodies at rest. One moving body on its own can use `combine='squares'`, as in the table's first two rows.

## Part 4: bodies moved by the flow

| Model | Python | Parameters | Used in |
| --- | --- | --- | --- |
| 4.A Bodies in each other's flow (4.B with space curved) | `CarriedBodies(masses, places, velocities, transverse=False)` from `engine/carried.py`, stepped with `sim.step(dt)` | `transverse`: `False` for flat space, `'source'` for space curved by the flow relative to its body | [Each Body in the Others' Flow](../part4/each-body-in-the-others-flow.md) |
| 4.1 Moving with its own space | worked out exactly, not stepped: `studies/binary_regularized.py` (sympy), each body a geodesic of general relativity's first post-Newtonian metric in its usual time, with its own singular terms averaged away. The step from the model's time to that time is worked out in `studies/binary_model_time.py` for circles and `studies/binary_any_orbit.py` for any orbit. | which of the flow's corrections to keep | [Moving With Its Own Space](../part4/moving-with-its-own-space.md) |
| 4.2 A spinning body: the inflow with a swirl | `MetricCalculator(SpinningBody(chi))`, with `SpinningBody` in `studies/frame_dragging.py` | `chi`: the spin, $cJ/GM^2$, positive anticlockwise | [Spinning Bodies](../part4/spinning-bodies.md) |

```python
import math
from engine.carried import CarriedBodies
a = 1e8                                                    #two suns 100,000 km apart, on a circle
v = 0.5*math.sqrt(G*2*MS/a)
sim = CarriedBodies([MS, MS], [[a/2, 0.0], [-a/2, 0.0]], [[0.0, v], [0.0, -v]])
period = 2*math.pi*math.sqrt(a**3/(G*2*MS))                #386 s
for _ in range(4000):
  sim.step(period/4000)                                    #one orbit
print(sim.places())
```

## Part 5: gravitational waves

| Model | Python | Parameters | Used in |
| --- | --- | --- | --- |
| 5.A A plane wave as a flow of flat space | `SpecialFlowCalculator([], 2, wave=PlaneWave(...))` | `plus`, `cross`: the strains; `frequency`; `phasePlus`, `phaseCross`; `start`; `centre`; `along`, a direction in the plane for a wave crossing it (none: through it) | [Part 5](../part5/a-wave-is-a-flow-of-space.md) |
| A wave in the model: the flow, with space curved as in 2.2 (or general relativity's form, as a check) | `MetricCalculator(WaveSpacetime(wave, form))` | `form='flow'` or `'tt'` | [Part 5](../part5/a-wave-is-a-flow-of-space.md) |
| 5.1 The reaction carried by the flow | `SpecialFlowCalculator([body], 2, wave=ReactionFlow(body, m))`, with `ReactionFlow` from `engine/radiation.py` | `body`, the heavy body, at rest; `m`, the mass of the light body whose orbit makes the waves | [Part 5](../part5/losing-energy-through-the-flow.md) |
| 5.2 The waves carried as a field | `engine/wave_field.py`: `WaveField` (stepped in time), `harmonicField` (one harmonic at a time), `harmonicFieldOn` (the same, on another background, such as the flowing space round a mass) | `l`, the mode; `k`, the harmonic's wavenumber; `line`, the stretched radial grid (`Line`); `sigmas`, the source on it | [Part 5](../part5/carrying-the-waves.md) |
| 5.B Space from the flow alone, at the second order | `engine/second_order.py`: `TwoBodies(nu, 'flow')`; solved for two bodies on a circle by `studies/second_order_alone_smeared.py` | as for 5.3 | [Part 5](../part5/the-second-order.md) |
| 5.3 The near zone fed back | `engine/second_order.py`: `TwoBodies(nu, model)`, two bodies at the second order beyond Newton by Hamilton's equations; `fieldConstants`, the field's pull found by quadrature | `model`: `'GR'`, `'flow'` (the flow alone, Wilson and Mathews') or `'flow+field'`; `nr`, `nt`, `nphi`, the quadrature. The flow's own terms are Wilson and Mathews' Hamiltonian, which the two-body solve (`studies/second_order_circle_smeared.py` and `studies/second_order_alone_smeared.py`) confirms | [Part 5](../part5/the-second-order.md) |
| 5.C The near zone in the motion only, not in the waves' source | `studies/second_order_timing.py`, which builds the flux with and without the near zone in the waves' source | none | [Part 5](../part5/the-waves-at-the-second-order.md) |

```python
from engine.waves import PlaneWave
calc = SpecialFlowCalculator([], 2, wave=PlaneWave(plus=1e-3, frequency=1.0))   #no bodies, the wave alone
```

A binary's waves (`engine/radiation.py`: `Binary`, `BinaryWave`, `OutgoingWave`) are built from its orbit and give a
wave's flow at each place and time.

## Part 7: the expanding universe

| Model | Python | Parameters | Used in |
| --- | --- | --- | --- |
| 7.1 Space with a density, round a star | `DarkEnergyFlow`, in `studies/dark_energy_runs.py`: `SpecialFlowCalculator` with $u^2 = 2GM/r + H^2r^2$ | `mass`; `hubble`, the rate $H$; `way`: `'seam'` (the model), `'in'`, `'out'`, or `'rest'` (the flow from rest) | [Round a Star](../part7/round-a-star.md) |
| 7.1 Space with a density, matter and dark energy | `Universe`, in `studies/universe_light.py`: a `Spacetime` moved through by `MetricCalculator` | `h0`, the rate today; `share`, dark energy's share of the density today (0 for matter alone) | [Light Across the Universe](../part7/light.md) |

## Which study runs which

| Page | Studies |
| --- | --- |
| The four tests | `four_tests.py`, `redshift_pulses.py`, `part1_examples.py` (the players on The Bending of Light and The Shapiro Time Delay) |
| Black and white holes | `black_holes.py`, `white_holes.py`, `hole_maps.py` |
| Rotating black holes | `kerr_paths.py`, `kerr_comparison.py`, `kerr_momentum_step.py` |
| Potential Flow | `two_body_tests.py` (its direction on the command line: `g`, `eikonal`, `eikonal-exact`), `multi_body_clocks.py`, `flow_gravity.py`, `part2_scorecard.py` |
| Hollow Sphere | `hollow_sphere.py`, `hollow_sphere_curved.py` |
| Curved Space | `lapse_two_bodies.py`, `hollow_sphere_curved.py`, `multi_body_pn.py`, `constraints.py`, `part2_scorecard.py` |
| The Flow Corrected | `corrected_flow.py`, `part2_scorecard.py` |
| Multiple Bodies | `three_bodies.py`, `part2_scorecard.py` |
| Seams (the interlude) | `seam_unit_lapse.py`, `streams_carrier.py`, `seam_sweep.py`, `seam_crossing.py`, `seam_rules.py`, `seam_smallest.py`, `seam_energy.py`, `seam_frames.py`, `seam_moving.py`, `seam_space.py`, `seam_flow.py`, `seam_stretch.py`, `white_black_pair.py`, `white_black_moving.py`, `eccentric_light.py`, `seam_players.py` |
| Carrying the Flow | `moving_bodies.py`, `turning_eikonal.py` |
| Turning Flow and Turning Flow, Curved (Rabbit Holes) | `lapse_moving.py`, `turning_eikonal.py` |
| One Potential | `lapse_moon.py`, `light_two_rays.py`, `lapse_moving.py`, `de_sitter.py` |
| Each Body in the Others' Flow | `carried_bodies.py` (its tests on the command line: `binary`, `nordtvedt`, `plots`), `lapse_moon.py` |
| Moving With Its Own Space | `binary_regularized.py`, `eccentric_bodies.py` (on `eccentric_flow.py`'s flow) |
| Spinning Bodies | `frame_dragging.py` |
| Part 5 | `grav_wave.py`, `grav_wave_curved.py`, `wave_source.py`, `flow_reaction.py`, `binary_inspiral.py`, `binary_waves.py`, `binary_outgoing.py`, `wave_field.py`, `wave_field_inspiral.py`, `wave_field_reaction.py`, `wave_field_eccentric.py`, `wave_field_next.py`, `wave_field_tail.py`, `wave_field_pn.py`, `wave_field_chirp.py`, `second_order_space.py`, `second_order_field.py`, `second_order_energy.py`, `second_order_phasing.py`, `second_order_feedback.py`, `second_order_flow.py`, `second_order_split.py`, `second_order_flow_rule.py`; two bodies on a circle, solved: `second_order_redshift.py`, `second_order_clock_bodies.py`, `second_order_clock_field.py`, `second_order_clock_smeared.py`, `second_order_clock_whole.py`, `second_order_motion_smeared.py`, `second_order_circle_smeared.py`, `second_order_alone_smeared.py`, `second_order_cross_self.py`; the waves at the second order: `second_order_flux.py`, `second_order_source.py`, `second_order_quadrupole.py`, `second_order_quadrupole_any.py`, `second_order_quadrupole_model.py`, `second_order_timing.py`, `second_order_wave_grid.py`, `second_order_odd_moments.py` |
| Part 6 | `horizon_peeling.py` |
| The Expanding Universe | `space_as_substance.py` (part C) |
| Round a Star | `space_as_substance.py` (part C), `dark_energy_checks.py` (parts 1 and 6), `dark_energy_runs.py` (part 1) |
| Light Across the Universe | `dark_energy_checks.py` (part 2), `universe_light.py` |
| What Comes From Outside | `ball_law.py`, `constraints.py`, `field_from_bodies.py` |
| The Step and the Geodesic | `part1_examples.py` |
| How Much Gravity Can Go in the Clocks? | `metric_checks.py` |
| Each Body Separately | `split_bodies.py` |
| Flows With Curl | `curl_flows.py` |
| What Is Kept for Space | `space_conservation.py` |
| If Space Could Not Be Squeezed, If Space Piled Up, Other Flows in Dark Energy | `space_as_substance.py` |
| If Space Piled Up | `halo_inflow.py` |
| Streams That Cross | `crossing_streams.py` |
| Other Flows in Dark Energy, Dark Energy Round a Galaxy | `dark_energy_checks.py`, `dark_energy_runs.py` |
| Dark Energy Round a Galaxy | `dark_energy_pair.py`, `dark_energy_pair_runs.py` |
| A Halo That Forms | `forming_halo.py` |
| If Space Were Both | `unified_fluid.py` |
| Two Flows at Once, and its pages | `flow_superposition.py`, `three_waves.py` |
| One Time or Many | `light_two_rays.py`, `eccentric_light.py` |
| Where Relativity Changes Clocks | `seam_clocks.py` |
| Two Checks on Every Model | `conserved_quantities.py`, `flow_gravity.py` |

Studies that compare several models name them in a `MODELS` list at the top, and build each with a `spacetime(model)`
function: the names in the pages' tables are those names, written out. Several take a chosen set on the command line,
for example:

```bash
python3 studies/lapse_moon.py 90 differenced "models=GR|turning, flat"
```
