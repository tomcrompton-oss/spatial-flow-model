"""
the waves' pull on the bodies, read from the field at the bodies: the third step of notes/trace-free-field-design.md.
wave_field_inspiral.py set the radiation reaction's strength by the power the wave grid carries far away; here the
reaction is the field itself where the bodies are, and the power far away is what it is checked against

the reaction field. for a field that obeys a linear wave equation, the part that does work on its source is half the
retarded field less the advanced (Dirac's). outside the source each mode of the retarded field is C h_l(kr), and
(retarded - advanced)/2 is C j_l(kr) everywhere, the source included: a standing wave, regular at the centre, fixed by
the outgoing amplitude C that the grid reads far out (engine/wave_field.py standing). so the grid gives the reaction
field at the bodies

which parts of the field. GR's field in harmonic form, h = (4G/c^4) psi, psi = integral tau_ret/|x - x'|, has three
parts, each carried on the grid in the modes that turn at twice the orbit's frequency. the reaction's leading order,
(v/c)^5 beyond Newton, comes from one standing mode of each (its first term in kr, j_l(kr) ~ (kr)^l/(2l+1)!!):

  A = h^00, l = 2      source tau^00 = rho c^2: S = psi^00 in (l, m) = (2, 2)
  B = h^0i, l = 1      source tau^0i = rho c v^i: V = psi^0x + i psi^0y in (1, -1)
  D = h^ij, l = 0      source tau^ij, the bodies' momentum flux and the field's cross stress: H's (0, 0), as
                       wave_field.py carries it - uniform across the binary

in harmonic form a body feels all three, two of them through its velocity. a change of the time and space coordinates
(x^i -> x^i + D_ij x^j/2, t -> t - (beta + x D x/(4c))/c, B = grad beta) takes the last two into h_00 alone, so the
whole reaction becomes one potential (the reaction's change to the lapse, g_00 = -1 - 2 Phi/c^2):

  Phi = -(c^2/2) [A/2 + (2/c) d beta/dt + x . D'' . x/(2c^2)]

for point bodies on Newton's circle the three parts are A = -(2G/15c^7) x I^(5) x, B = (2G/3c^6) I^(4) x and
D = -(2G/c^5) I''' (I the mass's second moment), and Phi is Burke and Thorne's (G/5c^5) x Q^(5) x - the potential the
model's flow already takes, through Bernoulli's equation (engine/radiation.py ReactionFlow). here each part is the
grid's instead, and Phi is formed from them

so the chain is the model's: the field at the bodies -> the potential -> the flow (Bernoulli) -> the movement (the
model's own step) and the clock (1/gamma of the speed through the flow). nothing in it is set by the power far away.
the check is that the orbit loses energy at the rate the waves carry it off: the TT power through a far sphere, from
H's, P's and Z's l = 2 and 4 modes (wave_field.py power), which are other parts of the field than the three that pull.
they agree only because the field keeps its source's conservation law

the binary: 10 and 1 solar masses, at GM/c^2 r = 0.004 and 0.002 (wave_field_inspiral.py's), the grid's steps
0.00625 a near the centre, under 0.0085 a out to the light body, and 0.75 a far out, point bodies by Richardson's rule
from W = 0.1 and 0.05. the grid gives
the reaction potential as a multiple rho of Burke and Thorne's for that binary: a complex number, its size and its phase
(a phase moves part of the potential into step with the orbit's position, where it does no work). the orbit is moved
as in wave_field_inspiral.py (the light body round the heavy one, held at the origin, the potential's turning locked
to it) with Burke and Thorne's potential times rho, 60 orbits at 8000 steps an orbit and at 4000 (the step's
convergence), each less a control without the reaction

what is not done: the potential is the standing field's first term in kr (the next is (kr)^2/(2(2l+3)) of it, 2e-3
here, of the order beyond the one the model and the source keep); and the field is read for the orbit at its start,
its turning following the body (the orbit shrinks 0.05% over the run)

writes logs/modelChecks/waveFieldReaction_<datetime>/summary.log, parts.csv and orbits_r<km>_<steps>.csv

run: python3 studies/wave_field_reaction.py     (the grid's four runs: about an hour and a quarter on 4 cores)
     WAVE_INNER=1200 python3 studies/wave_field_reaction.py     (a coarser grid, to see the grid converge)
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
from engine.wave_field import harmonic, standing
import wave_field as WF
import wave_field_inspiral as WI
from flow_reaction import M, m, RADII, STEPS

FINE = 4
PERIODS = int(os.environ.get('WAVE_PERIODS', 20))   #read before the sponge's first reflection comes back to the
#reading radius (22 periods): after it, V's far reading turns by 1.8e-3 rad in three steps, while the field at the
#bodies does not change (notes/trace-free-field-design.md)
INNER = int(os.environ.get('WAVE_INNER', 2400))   #the grid points over which its step widens from the centre's:
#2400 keeps it under 0.0085 a out to the light body (0.91 a), 160 lets it reach 0.056 a there
SMEARINGS = (0.1, 0.05)
PULL = [(2, 2), (1, -1)]           #S's and V's modes; their waves go as e^{-i omega t} and e^{+i omega t}


def matter(line, a, Omega, W, m1, m2):
  """tau^00 = rho c^2 in S's mode and tau^0x + i tau^0y = rho c (v_x + i v_y) in V's, at t = 0 (wave_field.py's
  bodies): (modes, sources, the sign of each one's frequency)"""
  ct, wt = np.polynomial.legendre.leggauss(WF.N_THETA)
  theta = np.arccos(ct)
  phi = 2*math.pi*np.arange(WF.N_PHI)/WF.N_PHI
  T, F = np.meshgrid(theta, phi, indexing='ij')
  weight = (wt[:, None]*np.full(WF.N_PHI, 2*math.pi/WF.N_PHI)[None, :]).ravel()
  n = np.column_stack([(np.sin(T)*np.cos(F)).ravel(), (np.sin(T)*np.sin(F)).ravel(), np.cos(T).ravel()])
  Y = [np.conj(harmonic(l, mm, T, F)).ravel() for l, mm in PULL]
  out = np.zeros((2, len(line)), dtype=complex)
  w = W*a
  for i, r in enumerate(line.r):
    if r == 0 or r > 12*a:
      continue
    X = r*n
    S = np.zeros(len(X))
    V = np.zeros(len(X), dtype=complex)
    for mass, share in ((m1, m2/(m1 + m2)), (m2, -m1/(m1 + m2))):
      d = X - np.array([share*a, 0.0, 0.0])
      rho = mass*(2*math.pi*w*w)**-1.5*np.exp(-np.einsum('ij,ij->i', d, d)/(2*w*w))
      S += rho*C*C
      V += rho*C*(1j*share*Omega*a)
    out[0, i] = np.sum(weight*S*Y[0])
    out[1, i] = np.sum(weight*V*Y[1])
  return list(PULL), out, [-1, 1]


def grid(job):
  """the wave grid for the binary at r0 with smearing W: (r0, W, its rows)"""
  r0, W = job
  x = G*(M + m)/(C*C*r0)
  _, res = WF.run('reaction', dict(x=x, m1=M, m2=m, fine=FINE, fineFar=1, inner=INNER, run=PERIODS, W=W, extra=matter))
  return r0, W, res


def parts(res, which=2):
  """from a grid run: the three parts' coefficients and the potential's, each as z with the part = Re[z e^{i omega t}
  (x - i y)^2] (beta for B), from the grid's reading (which = 2) or the exact outgoing solution for the same source
  (which = 3); and the same for point bodies by the formulas. the binary is at angle Omega t"""
  a, Omega, mu, rows = res['a'], res['Omega'], res['mu'], res['rows']
  w = 2*Omega
  k = w/C
  r = WF.READ*2*math.pi/k
  H0 = rows[0]
  S, V = rows[-2], rows[-1]
  cH = standing(0, k, r, H0[which])
  cS = standing(2, -k, r, S[which])
  cV = standing(1, k, r, V[which])
  g = 4*G/C**4
  zA = g*2*np.conj(cS)*k*k/15*0.25*math.sqrt(15/(2*math.pi))      #A = 2 Re[cS j_2 Y_22 e^{-i w t}]
  zB = 0.5*g*cV*k/3*math.sqrt(3/(8*math.pi))                      #beta = Re[zB e^{iwt}(x - iy)^2]
  zD = 0.5*g*cH/math.sqrt(4*math.pi)                              #x D x = Re[zD e^{iwt}(x - iy)^2]
  q = mu*a*a                                                      #I_xx - I_yy + 2i I_xy = q e^{i w t}
  fA = -G/(15*C**7)*(1j*w)**5*q
  fB = 0.5*G/(3*C**6)*(1j*w)**4*q
  fD = 0.5*(-2*G/C**5)*(1j*w)**3*q
  pot = lambda A, B, D: -(C*C/2)*(A/2 + (2/C)*1j*w*B + (1j*w)**2*D/(2*C*C))
  return dict(A=zA, B=zB, D=zD, Phi=pot(zA, zB, zD)), dict(A=fA, B=fB, D=fD, Phi=pot(fA, fB, fD),
                                                          BT=G/(5*C**5)*0.5*(1j*w)**5*q)


def lightStep():
  """the grid's step at the light body, in units of the separation"""
  from engine.wave_field import Line
  x = G*(M + m)/(C*C*RADII[0])
  line = Line(0.025/FINE, 0.75, INNER, 10.0)
  i = int(np.searchsorted(line.r, M/(M + m)))
  return line.r[i + 1] - line.r[i]


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'waveFieldReaction_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  with Pool(len(RADII)*len(SMEARINGS)) as pool:
    got = pool.map(grid, [(r0, W) for r0 in RADII for W in SMEARINGS])
  res = {(r0, W): q for r0, W, q in got}
  rich = lambda f, g: (4*g - f)/3
  lines = ['the radiation reaction read from the wave grid\'s field at the bodies, for a %g solar-mass body round a %g'
           ' solar-mass one, and the orbit it drives through the model\'s flow' % (m/MS, M/MS),
           'integrators: the wave grid as studies/wave_field.py (RK4; steps 0.00625 a near the centre, widening over %d'
           ' points (%.4f a at the light body) to 0.75 a far out,'
           ' read at %d wavelengths after %d periods), point bodies by Richardson\'s rule from W = %g and %g; the orbit'
           ' by the momentum step (the midpoint rule), %d and %d steps an orbit, 60 orbits'
           % (INNER, lightStep(), WF.READ, PERIODS, *SMEARINGS, STEPS, STEPS//2), '',
           'THE FIELD AT THE BODIES: each part over its point-body formula (harmonic form; grid, and the exact outgoing'
           ' solution for the same source)']
  rho, kappa, table = {}, {}, []
  for r0 in RADII:
    got = {}
    for W in SMEARINGS:
      R = res[(r0, W)]
      got[W] = (parts(R, 2), parts(R, 3)[0], WF.power(R['rows'], R['Omega'])
                / (32/5*G*R['mu']**2*R['a']**4*R['Omega']**6/C**5))
    fm = got[SMEARINGS[0]][0][1]
    gridParts = {p: rich(got[SMEARINGS[0]][0][0][p], got[SMEARINGS[1]][0][0][p]) for p in 'ABD'}
    gridParts['Phi'] = rich(got[SMEARINGS[0]][0][0]['Phi'], got[SMEARINGS[1]][0][0]['Phi'])
    exactParts = {p: rich(got[SMEARINGS[0]][1][p], got[SMEARINGS[1]][1][p]) for p in ('A', 'B', 'D', 'Phi')}
    kappa[r0] = rich(got[SMEARINGS[0]][2], got[SMEARINGS[1]][2])
    rho[r0] = gridParts['Phi']/fm['BT']
    lines.append('  r0 = %g km (G M/c^2 r0 = %.4f); the formulas\' Phi over Burke and Thorne\'s: %.12f'
                 % (r0/1e3, G*M/(C*C*r0), abs(fm['Phi']/fm['BT'])))
    for p, name in (('A', 'A = h^00 (l = 2)'), ('B', 'B = h^0i (l = 1)'), ('D', 'D = h^ij (l = 0)'),
                    ('Phi', 'the potential')):
      zg, ze = gridParts[p]/fm[p], exactParts[p]/fm[p]
      lines.append('    %-18s grid %.6f, phase %+.2e rad; exact %.6f, phase %+.2e rad'
                   % (name, abs(zg), np.angle(zg), abs(ze), np.angle(ze)))
      table.append((r0, p, zg.real, zg.imag, ze.real, ze.imag))
    lines.append('    the potential over Burke and Thorne\'s (rho): %.6f %+.6fi; the power far away over the quadrupole'
                 ' formula\'s (kappa): %.6f' % (rho[r0].real, rho[r0].imag, kappa[r0]))
  print('\n'.join(lines), flush=True)
  with open(os.path.join(folder, 'parts.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['r0 (m)', 'part', 'grid over formula (re)', '(im)', 'exact over formula (re)', '(im)'])
    w.writerows(table)
  #the flow's reaction has Z going as e^{-2i Omega t}: the same potential takes the conjugate multiple
  jobs = [(r0, np.conj(rho[r0]), s) for r0 in RADII for s in (STEPS, STEPS//2)] + \
         [(r0, None, s) for r0 in RADII for s in (STEPS, STEPS//2)]
  with Pool(len(jobs)) as pool:
    runs = {(j[0], j[1] is None, j[2]): rows for j, rows in pool.map(WI.inspiral, jobs)}
  lines += ['', 'THE ORBIT: rates fitted orbit by orbit (the first left out), each less its control\'s; the energy\'s'
            ' rate against the power the grid carries far away (kappa times the quadrupole formula\'s)',
            '  %8s %6s | %13s %13s %9s | %13s %13s %9s | %s'
            % ('r0 (km)', 'steps', 'dr/dt (m/s)', 'Peters', 'ratio-1', 'dE/dt (W/kg)', '-kappa power', 'ratio-1',
               'clock against GR\'s, worst orbit')]
  for r0 in RADII:
    for s in (STEPS, STEPS//2):
      rows, ctrl = runs[(r0, False, s)], runs[(r0, True, s)]
      with open(os.path.join(folder, 'orbits_r%g_%d.csv' % (r0/1e3, s)), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['t (s)', 'mean r (m)', 'mean E (J/kg)', 'mean quadrupole power (W/kg)', 'dtau/dt'])
        w.writerows([['%.9g' % q for q in row] for row in rows])
      fit = lambda data, col: np.polyfit(data[1:, 0], data[1:, col], 1)[0]
      dr, dE = fit(rows, 1) - fit(ctrl, 1), fit(rows, 2) - fit(ctrl, 2)
      peters = -64/5*G**3*m*M**2/(C**5*r0**3)
      carried = -kappa[r0]*rows[1:, 3].mean()
      clock = rows[:, 4]/np.sqrt(1 - 3*G*M/(C*C*rows[:, 1])) - 1
      lines.append('  %8g %6d | %13.5e %13.5e %9.2e | %13.5e %13.5e %9.2e | %.1e'
                   % (r0/1e3, s, dr, peters, dr/peters - 1, dE, carried, dE/carried - 1, np.abs(clock).max()))
      print(lines[-1], flush=True)
  lines.append('  (the orbit\'s energy and radius are GR\'s and the reaction is of the leading order, so the ratios part'
               ' at the first order beyond Newton, a few GM/c^2 r, as in flow_reaction.py)')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
