# The waves' source at the second order beyond Newton: a design note

December 2026. A working note, not a website page. It follows `notes/second-order-design.md`. That note found that,
with the carried field fed back (model 5.3), the bodies' motion at the second order is general relativity's. Their
waves at that order are still the model's only through the orbit: the waves' own source at that order is not built.
This note plans it and records each step's results.

## The target

General relativity's flux for a circular binary is
$$F = \frac{32c^5}{5G}\nu^2x^5\left[1 + f_1x + 4\pi x^{3/2} + f_2x^2 + \dots\right],\qquad
f_1 = -\tfrac{1247}{336} - \tfrac{35}{12}\nu,\qquad f_2 = -\tfrac{44711}{9072} + \tfrac{9271}{504}\nu + \tfrac{65}{18}\nu^2.$$
All the formulas used here are read from Blanchet's review, arXiv:1310.1528 v6 (2024), not quoted from memory:
- $f_2$, eq. 483;
- the flux in the source moments, eq. 457;
- the circle's moments, eqs. 448–454;
- Kepler's law to the second order, eq. 373;
- the source moments' general form, Theorem 7, eqs. 135–138;
- the near-zone metric and its potentials, eqs. 161–162;
- the pseudo-tensor, eqs. 51–56.

The metric of eq. 161 is the one `studies/second_order_flow.py` checked to be vacuum for a body in a tide.

## Step W1: general relativity's flux, rebuilt and split

Built as `studies/second_order_flux.py`. The run is `logs/modelChecks/secondOrderFlux_2026-12-13_15-41-45/`, with
the output in `notes/review/scratch/second_order_flux.txt`. It uses sympy, exactly.

The flux is rebuilt from the review's moments and orbit. It gives $f_1$ and $f_2$ exactly, with a difference of 0.
Switching the pieces on one at a time splits the $x^2$ coefficient. All of this is in harmonic coordinates:

| Piece | What it adds to $f_2$ | Equal masses |
| --- | --- | --- |
| the orbit at the first order | $\tfrac{10}{9}(3 - \nu)^2$ | +8.403 |
| the quadrupole at the first order ($A_1$, $B_0$) | $(11869 - 28458\nu + 8541\nu^2)/1764$ | +2.998 |
| the octupole and current quadrupole, Newtonian | $\tfrac{155}{56}(3 - \nu)(1 - 4\nu)$ | 0 |
| the orbit at the second order | $(65\nu - 12)/3$ | +1.417 |
| **the quadrupole at the second order ($A_2$, $B_1$)** | $-(6889 + 11671\nu + 1157\nu^2)/756$ | **−13.068** |
| the octupole and current quadrupole at the first order | $(1 - 4\nu)(7799 - 8152\nu)/3024$ | 0 |
| the hexadecapole and current octupole, Newtonian | $\tfrac{9280}{3969}(1 - 3\nu)^2$ | +0.146 |
| **$f_2$** | | **−0.104** |

For equal masses the odd moments carry $\Delta = 0$ and drop out.

**What the split says.** The quadrupole's second-order terms are by far the largest part of $f_2$, and they nearly
cancel the orbit's. They are also where the field's own energy and stress first enter the waves' source. Below the
second order the mass moments need only the bodies (the review's eq. 138, compact support). So $A_2$ and $B_1$ are
what the model must make its own.

## What the model has, and what it needs

- **Has.**
  - The quadrupole to the first order, with the grid's retardation (`wave_field_pn.py`, the seventh experiment).
  - The odd harmonics at the Newtonian order (the fifth experiment).
  - The tail (the sixth).
  - The orbit at the second order (model 5.3). That is in ADM's coordinates, and the moments here are in harmonic
    ones. So the orbit's part and the moments' part must be found in the same coordinates before they are added.
- **Needs.**
  1. **The source density $\Sigma = (\tau^{00} + \tau^{ii})/c^2$ to the second order, with its field terms.** In
     harmonic coordinates, $\tau^{\alpha\beta} = (c^4/16\pi G)\,\Box h^{\alpha\beta}$. So $\Sigma$ follows from the
     near-zone metric (eq. 161) by applying $\Box$ to $h^{\alpha\beta} = \sqrt{-g}\,g^{\alpha\beta} - \eta^{\alpha\beta}$,
     and using the potentials' own wave equations (eq. 162). This is the field "solved a second time from its own
     stress". Step W2, symbolic.
  2. **The 2PN quadrupole from $\Sigma$, for two bodies on a circle** (Theorem 7 with $\ell = 2$):
     $$I_{ij} = \int\hat x_{ij}\Sigma + \frac{1}{14c^2}\frac{d^2}{dt^2}\int\hat x_{ij}r^2\Sigma
     + \frac{1}{504c^4}\frac{d^4}{dt^4}\int\hat x_{ij}r^4\sigma
     - \frac{20}{21c^2}\frac{d}{dt}\int\hat x_{ijk}\Big(\Sigma_k + \frac{r^2}{18c^2}\partial_t^2\sigma_k\Big)
     + \frac{5}{54c^4}\frac{d^2}{dt^2}\int\hat x_{ijab}\Sigma_{ab}.$$
     The coefficients still have to be checked against eq. 137. Two regularizations are needed: Hadamard's at the
     bodies, for the compact terms, and the finite part at infinity, for the non-compact ones. The last term's
     $\Sigma_{ab}$ is the stress the carried field is sourced by, the cross stress among it. Step W3. The check is
     that it gives $A_2$ and $B_1$.
  3. **The model's own pieces in it.** $\hat W$ from the carried field's near zone (`crossField`), $\Sigma_{ab}$ from
     the carried field's source, and the retardation from the grid, as in the seventh experiment. Step W4.
  4. **The flux and the timing**, with the orbit and the moments in the same coordinates. Step D's orbit count is
     then redone with the model's own flux. Step W5.

**Why this cannot part from general relativity.** As at the first order, the model's carried field obeys space's
own evolution equation, and its source is general relativity's pseudo-tensor written in the flow's terms. So
agreement is expected. The work is to make each piece the model's own, and to find any place where the model's
construction leaves a piece out, as the flow alone left out the field's part of space (step C).
