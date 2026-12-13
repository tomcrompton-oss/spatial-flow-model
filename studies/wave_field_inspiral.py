"""
a binary losing the energy its waves carry, with the waves carried on a grid (studies/wave_field.py) and the loss
riding in the flow (studies/flow_reaction.py): the second step of notes/trace-free-field-design.md. the chain is the
model's own throughout:

  the potential   the heavy body's river, phi with u = grad phi (|u| = sqrt(2GM/r)), and the reaction's change to it,
                  dphi, from Bernoulli's equation d dphi/dt + u . grad dphi = -kappa Phi_RR (engine/radiation.py
                  ReactionFlow: Phi_RR is Burke and Thorne's potential, (G/5c^5) x_i x_j Q^(5)_ij)
  the flow        u + grad dphi
  the movement    the model's own step (engine/flow.py SpecialFlowCalculator, the momentum step): dx/dt = u + w,
                  dp/dt = -grad(u . p), w the body's velocity through the space it is in
  the clock       proper time at 1/gamma(w): the body's speed through its space sets its time dilation

and the waves set kappa: the power the wave grid measures leaving a binary of the same masses at the same separation,
over the quadrupole formula's. the grid is wave_field.py's (the bodies' stress and the field's cross stress, carried
by the wave equation, read far out), with the step near the centre at 0.00625 a, as the heavy body (0.09 a from the
centre) needs; its point bodies by Richardson's rule from smearings W = 0.1 and 0.05. so the reaction is not put in at
the strength of a formula but at the strength the carried waves have

what this does not do: the reaction is set by the power far away (energy balance), not read from the field at the
bodies. that would need the field's time-odd part there, (v/c)^5 of it, and all its components (h_00 and h_0i too, not
only the spatial ones this grid carries): notes/trace-free-field-design.md

the run: a 1 solar-mass body round a 10 solar-mass one (held at the origin, as flow_reaction.py), circular at
GM/c^2 r = 0.004 and 0.002, 60 orbits at 8000 steps an orbit, with the reaction and without (the control: the step's
own energy creep, taken off). checks, orbit by orbit:

  the radius's rate    against Peters' -(64/5) G^3 m M^2/(c^5 r^3) times kappa
  the energy's rate    the orbit's energy (the model's, per unit mass) against kappa times the quadrupole formula's
                       power from the run's own quadrupole: the waves' energy leaving and the orbit's going
  the clock            dtau/dt over each orbit against GR's for a circular orbit, sqrt(1 - 3GM/(c^2 r)), as the
                       orbit shrinks

writes logs/modelChecks/waveFieldInspiral_<datetime>/summary.log and orbits_r<km>_<reaction|control>.csv

run: python3 studies/wave_field_inspiral.py     (the grid's four runs take most of it: about an hour on 4 cores)
"""
import csv
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.constants import C, G, MS
from engine.logger import LOG_DIR
from engine.flow import SpecialFlowCalculator, Particle, Body
from engine.radiation import ReactionFlow, quadrupole_derivatives
import wave_field as WF
from flow_reaction import M, m, RADII, ORBITS, STEPS, energy

FINE = 4                       #the grid's steps over wave_field.py's: 0.00625 a near the centre
SMEARINGS = (0.1, 0.05)


class GridReaction(ReactionFlow):
  """ReactionFlow with Burke and Thorne's potential times kappa: the power the wave grid carries over the quadrupole
  formula's"""

  def __init__(self, body, mass, kappa):
    super().__init__(body, mass)
    self.k *= kappa


def grid(job):
  """the wave grid for the binary of M and m at separation r0: (r0, W, its power over the quadrupole formula's)"""
  r0, W = job
  x = G*(M + m)/(C*C*r0)
  name, res = WF.run('inspiral', dict(x=x, m1=M, m2=m, fine=FINE, fineFar=1, W=W))
  quad = 32/5*G*res['mu']**2*res['a']**4*res['Omega']**6/C**5
  return r0, W, WF.power(res['rows'], res['Omega'])/quad, res['rows']


def inspiral(job):
  """60 orbits from r0 (job: r0, kappa and optionally the steps an orbit), the reaction at kappa (None: the
  control; complex, a phase too). returns the rows, orbit by orbit: t, the mean
  radius, the mean energy per unit mass, the quadrupole formula's mean power per unit mass, dtau/dt over the orbit"""
  r0, kappa = job[:2]
  steps = job[2] if len(job) > 2 else STEPS
  body = Body(M)
  rf = GridReaction(body, m, kappa) if kappa is not None else None
  calc = SpecialFlowCalculator([body], 2, wave=rf)
  p = Particle()
  p.pos = np.array([r0, 0.0])
  calc.initPV(p, np.array([0.0, math.sqrt(body.GM/r0)]))
  period = 2*math.pi*math.sqrt(r0**3/body.GM)
  dt = period/steps
  rows, sums, n, angle, last = [], np.zeros(3), 0, 0.0, math.atan2(p.pos[1], p.pos[0])
  t0, tau0 = p.t, p.pt
  for _ in range(ORBITS*steps):
    if rf:
      rf.prepare(p)
    calc.move(p, dt)
    xx, xy, yy, zz = quadrupole_derivatives(p.pos, p.v, body.GM, m, (3,))[3]
    sums += (np.linalg.norm(p.pos), energy(body, p), G/(5*C**5)*(xx*xx + 2*xy*xy + yy*yy + zz*zz)/m)
    n += 1
    a = math.atan2(p.pos[1], p.pos[0])
    angle += (a - last + math.pi) % (2*math.pi) - math.pi
    last = a
    if angle >= 2*math.pi:
      angle -= 2*math.pi
      rows.append((p.t, *(sums/n), (p.pt - tau0)/(p.t - t0)))
      sums, n, t0, tau0 = np.zeros(3), 0, p.t, p.pt
  return job, np.array(rows)


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'waveFieldInspiral_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  with Pool(len(RADII)*len(SMEARINGS)) as pool:
    got = pool.map(grid, [(r0, W) for r0 in RADII for W in SMEARINGS])
  power = {(r0, W): q for r0, W, q, _ in got}
  kappa = {r0: (4*power[(r0, SMEARINGS[1])] - power[(r0, SMEARINGS[0])])/3 for r0 in RADII}
  lines = ['a %g solar-mass body round a %g solar-mass one, moved by the model\'s own step through the flow, the'
           ' radiation reaction in the flow\'s potential at the strength the wave grid carries' % (m/MS, M/MS),
           'integrators: the wave grid as studies/wave_field.py, its steps 0.00625 a near the centre and 0.75 a far'
           ' out, point bodies by Richardson\'s rule from W = %g and %g; the orbit by the momentum step (the midpoint'
           ' rule), %d steps an orbit, %d orbits' % (*SMEARINGS, STEPS, ORBITS), '',
           'THE WAVES: the grid\'s power over the quadrupole formula\'s, for the binary of these masses at r0']
  for r0 in RADII:
    lines.append('  r0 = %g km (G M/c^2 r0 = %.4f): W = %g: %.6f, W = %g: %.6f; point bodies (kappa): %.6f'
                 % (r0/1e3, G*M/(C*C*r0), SMEARINGS[0], power[(r0, SMEARINGS[0])], SMEARINGS[1],
                    power[(r0, SMEARINGS[1])], kappa[r0]))
  print('\n'.join(lines), flush=True)
  jobs = [(r0, k) for r0 in RADII for k in (kappa[r0], None)]
  with Pool(len(jobs)) as pool:
    runs = dict(pool.map(inspiral, jobs))
  lines += ['', 'THE ORBIT: rates fitted orbit by orbit (the first left out), each less the control\'s',
            '  %8s %9s %8s | %13s %13s %9s | %13s %13s %9s | %s'
            % ('r0 (km)', 'GM/c^2 r', 'kappa', 'dr/dt (m/s)', 'kappa Peters', 'ratio-1', 'dE/dt (W/kg)',
               '-kappa power', 'ratio-1', 'clock: dtau/dt over GR\'s sqrt(1 - 3GM/c^2 r), less 1, worst orbit')]
  for r0 in RADII:
    k = kappa[r0]
    rows, ctrl = runs[(r0, k)], runs[(r0, None)]
    for which, data in (('reaction', rows), ('control', ctrl)):
      with open(os.path.join(folder, 'orbits_r%g_%s.csv' % (r0/1e3, which)), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['t (s)', 'mean r (m)', 'mean E (J/kg)', 'mean quadrupole power (W/kg)', 'dtau/dt'])
        w.writerows([['%.9g' % q for q in row] for row in data])
    fit = lambda data, col: np.polyfit(data[1:, 0], data[1:, col], 1)[0]
    dr, dE = fit(rows, 1) - fit(ctrl, 1), fit(rows, 2) - fit(ctrl, 2)
    peters = -64/5*G**3*m*M**2/(C**5*r0**3)
    power_ = rows[1:, 3].mean()
    clock = rows[:, 4]/np.sqrt(1 - 3*G*M/(C*C*rows[:, 1])) - 1
    lines.append('  %8g %9.4f %8.5f | %13.5e %13.5e %9.2e | %13.5e %13.5e %9.2e | %.1e (radius fell %.2f%%)'
                 % (r0/1e3, G*M/(C*C*r0), k, dr, k*peters, dr/(k*peters) - 1, dE, -k*power_, dE/(-k*power_) - 1,
                    np.abs(clock).max(), 100*(1 - rows[-1, 1]/rows[0, 1])))
    print(lines[-1], flush=True)
  lines.append('  (the orbit\'s energy and radius are GR\'s, and kappa and Peters are of the leading order, so the'
               ' ratios part at the first order beyond Newton, a few GM/c^2 r, as in flow_reaction.py; the clock is'
               ' the body\'s own time, from its speed through the flow alone)')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
