# The Bending of Light

!!! abstract "Key points"
    - Flowing space with special relativity bends light passing the Sun by the full amount that general relativity gives, which is 1.75 arcseconds at the Sun's edge and twice what Newton's gravity gives.
    - The simulation agrees with exact general relativity to better than 1 part in 10⁷, from the Sun's edge down to 7 Schwarzschild radii from a black hole.


Newtonian gravity also predicts that starlight bends round a massive body. Cavendish and Soldner both pointed this
out around 1800, and Einstein's first calculation, made in 1911 from the equivalence principle, gave the same value.
In 1915, as he completed general relativity, he found that this was only half the correct value, which is 1.75
arcseconds for light grazing the Sun.

![Starlight grazing the Sun bends towards it, through space flowing in towards the Sun, so from the Earth the star is seen a small angle δφ away from its true direction; b is the closest approach (the angle much exaggerated)](images/bending.svg)

*Starlight passing the Sun bends towards it, so the star is seen a small angle from its true direction. The angle is much exaggerated.*

The simulation can use different calculators:

- **Newtonian**: Newton's law of gravitation. The particle's mass doesn't enter, so light is bent, but $c$ is no
  limit, and photons speed up and slow down.
- **Newtonian flow**: the mechanics of flowing space from [Newtonian](../mechanics/newtonian.md). It should give the
  same result as Newtonian.
- **Special relativistic**: special relativity with Newton's gravity acting on the light's energy. Light is bent
  and keeps to $c$, and we expect half the deflection.
- **Special flow**: the mechanics of flowing space with special relativity, from
  [Special Relativistic](../mechanics/special-relativistic.md). This is the flow model.

The simulation sends light from 10 AU on the far side of the Sun to 10 AU on the near side, on a path passing the
Sun's centre at $b = 7\times10^8$ m, which the simulation takes as one solar radius, with steps that shrink as the
light nears the Sun. The general
relativity approximation is $\delta\phi \approx 4GM/c^2b$; exact general relativity is the full deflection integral
(see [References](../../references/references.md)).

| Calculator | Simulated deflection (rad) | Deflection (arcsec) | Exact general relativity (rad) |
| --- | --- | --- | --- |
| Newtonian | 4.2202 × 10⁻⁶ | 0.87 | 8.4408 × 10⁻⁶ |
| Newtonian flow | 4.2200 × 10⁻⁶ | 0.87 | 8.4408 × 10⁻⁶ |
| Special relativistic | 4.2202 × 10⁻⁶ | 0.87 | 8.4408 × 10⁻⁶ |
| Special flow | 8.4408 × 10⁻⁶ | 1.74 | 8.4408 × 10⁻⁶ |

The first three give half the observed deflection, as anything short of general relativity does: Newtonian gravity
gives 0.49997 of general relativity's, Newtonian flow 0.49995 and special relativity 0.49998. Special flow gives the full deflection, and agrees
with exact general relativity to **1.5 parts in 10⁸**. Its 1.74″ is a little less than the 1.75″ quoted for the Sun's
edge only because the simulation takes the Sun's radius as a round $7\times10^8$ m, and the measured radius is
$6.957\times10^8$ m. At the measured radius the deflection is 1.75″. One subtlety: light started off the axis where space is flowing
in at $u$ has general relativity's impact parameter $b/(1 + u/c)$, not $b$, so it passes a little closer than $b$ (by
4.4 parts in 10⁵, starting at 10 AU) and bends that much more than $4GM/c^2b$. The comparison is with exact general
relativity at the light's own impact parameter.

Why flowing space gives twice Newton's bending can be worked out from the flow directly. The light's path through
the flow turns out to be exactly general relativity's path for light round a body.

??? derivation "The light's path through the flow"
    Think of the light as a wave, with $\mathbf k$ the wave's direction through space, its size $2\pi$ divided by
    the wavelength. The wave moves at $c$ through the space round it, and space moves inward at $u = \sqrt{2GM/r}$.
    Counted by the flow's clocks, which keep the distant observer's time, its frequency is then

    $$
    \omega = c\,|\mathbf k| - u\,k_r
    $$

    where $k_r$ is the outward part of $\mathbf k$. The flow does not change with time, so $\omega$ stays the same
    along the light's path. The flow is the same in every direction round the Sun, so $L = r\,k_\phi$, the part of
    $\mathbf k$ across the line to the Sun multiplied by the distance, stays the same too. Squaring the equation
    above, with $|\mathbf k|^2 = k_r^2 + L^2/r^2$, gives

    $$
    \left((c^2 - u^2)\,k_r - u\,\omega\right)^2 = c^2\left(\omega^2 - (c^2 - u^2)\frac{L^2}{r^2}\right)
    $$

    The light moves at $c$ along $\mathbf k$ through space, and is carried with the space:

    $$
    \frac{dr}{dT} = \frac{c\,k_r}{|\mathbf k|} - u,
    \qquad
    \frac{d\phi}{dT} = \frac{c\,L}{r^2\,|\mathbf k|}
    $$

    Dividing the second by the first, and using the two equations above, the time drops out and leaves the shape of
    the path:

    $$
    \frac{d\phi}{dr} = \frac{1}{r^2\sqrt{\dfrac{1}{b^2} - \dfrac{1}{r^2}\left(1 - \dfrac{r_s}{r}\right)}}
    $$

    Here $b = cL/\omega$ is the impact parameter, and $r_s = 2GM/c^2$, so that $u^2/c^2 = r_s/r$. This is exactly
    general relativity's path for light passing a body. Adding up the turning from far away to the closest approach
    and out again, the path turns by $\pi$ and a little more, and to the first order in $r_s/b$ the little more is

    $$
    \delta\phi = \frac{2r_s}{b} = \frac{4GM}{c^2 b}
    $$

    A Newtonian particle at the speed of light follows instead

    $$
    \frac{d\phi}{dr} = \frac{1}{r^2\sqrt{\dfrac{1}{b^2} + \dfrac{r_s}{b^2 r} - \dfrac{1}{r^2}}}
    $$

    which turns it by $r_s/b$, half as much. Near the closest approach, where $r$ is close to $b$, gravity's term is
    about the same size in both, $r_s/r^3$ in the flow's and $r_s/(b^2 r)$ in Newton's. But the flow's term falls
    off faster with distance, and so it bends the path more sharply where the light is close to the Sun.

Replacing the Sun with a black hole of one solar mass, we can send light closer, by factors of ten and then to 7
Schwarzschild radii:

| Impact parameter (m) | Schwarzschild radii | Simulated (rad) | Exact general relativity (rad) | Simulated ÷ exact − 1 | At a third of the step |
| --- | --- | --- | --- | --- | --- |
| 700,000,000 | 236,957 | 8.4407892 × 10⁻⁶ | 8.4407891 × 10⁻⁶ | 1.5 × 10⁻⁸ | 1.8 × 10⁻⁹ |
| 70,000,000 | 23,696 | 8.4412614 × 10⁻⁵ | 8.4412613 × 10⁻⁵ | 1.5 × 10⁻⁸ | 1.6 × 10⁻⁹ |
| 7,000,000 | 2,370 | 8.4459867 × 10⁻⁴ | 8.4459866 × 10⁻⁴ | 1.7 × 10⁻⁸ | 1.8 × 10⁻⁹ |
| 700,000 | 237 | 8.4936004 × 10⁻³ | 8.4936002 × 10⁻³ | 2.1 × 10⁻⁸ | 2.3 × 10⁻⁹ |
| 70,000 | 23.7 | 0.090091235 | 0.090091232 | 3.6 × 10⁻⁸ | 3.9 × 10⁻⁹ |
| 20,679 | 7.0 | 0.36776649 | 0.36776647 | 5.9 × 10⁻⁸ | 6.6 × 10⁻⁹ |

The simulation agrees with **exact** general relativity to a few parts in 10⁸ all the way in, and ten times better
at a third of the step (the step is second order). The weak-field approximation $4GM/c^2b$, by contrast, is 22% short
at 7 Schwarzschild radii: close to the hole it is the approximation that fails, not the flow.

**Test passed.**

<iframe src="../../../viewer/index.html?player&state=z1VfBitswEP2Vol5tr2THspNbDy0sFAq9LiEo9jhRq5WCJDtNQ_69Izkx7GGhF8P6Yo9Gmjczbx5YvpKBbFhCBglnRzYvV2J7HYwXkmVPwX46CevZ-NztQbdSH7KuVyr75YwmCXlvZ7vFPQsdol2JO5rzN2XOZNMJ5SCJjmeNC_XFWhNye9vDLSEWXK98DAqYq12HYbuc5jxlecrYjhUpZWnJssYN4dQgndwrGAEQ2FshD0c_ZfJCH0D7cBSrmrxko7HUhDRGGftYOH8JSKQV7ggtwXKwBDcFGbuX_usA9hJJi6djpScTOCOfc1HVLUdSnFGyJckdFYlB2C3COVDQeBkKQYoxbPcnUIjvSyTsYE1_elRzlG0L-kdIGuBD_EiJhrM3enGk3AHmYYUvSiiw53WxmlkofGFCmUiZVSiMvqeU_COSwvaiq8TMSkFO3pXKx2ZlVqnky5IKtIJROrNU8qVJZWJlVqkUy5JKLcqmrWeWSrE0qUyszCSV23jRRhu_wHzFeLamdUkprZNyxVe0yCitShbW6ariVcEzuq54vS7qskpYlfOizNia8bLAuArz7UXzO-TULbbtj_ApiBAr8vIVnrUHOwiFO-jpjIr373tLsQ8IUf9xy0ZCZNeBBd3A2AmmFsjDgGzThChxARuZPOAj0NQIJexo-7N0_u4G8TpajdHe9DEGVyH5d6nBTZsPsx9f8s2fwjVOvUd8kqavfWgDKwTtpA-TzXgY2V-IQz7L1h-DM0fnCULHbAL8iYONiW63fw" width="100%" height="520" loading="lazy" title="Light bending round a black hole"></iframe>

*Light passing a black hole of one solar mass at 4, 6, 10, 20 and 30 Schwarzschild radii, in the flow model (solid)
and under Newtonian gravity starting at $c$ (dashed). The moving grey points are space itself, falling into the hole at a speed chosen for the picture, faster closer in. Close to the hole the flow
model bends light several times as much, 57° against 14° at 4 Schwarzschild radii, and further out the ratio falls
towards the factor of two in the table (2.8 at 30 Schwarzschild radii, from 150 out on either side).* [Open full screen](../../../viewer/index.html?state=z1VfBitswEP2Vol5tr2THspNbDy0sFAq9LiEo9jhRq5WCJDtNQ_69Izkx7GGhF8P6Yo9Gmjczbx5YvpKBbFhCBglnRzYvV2J7HYwXkmVPwX46CevZ-NztQbdSH7KuVyr75YwmCXlvZ7vFPQsdol2JO5rzN2XOZNMJ5SCJjmeNC_XFWhNye9vDLSEWXK98DAqYq12HYbuc5jxlecrYjhUpZWnJssYN4dQgndwrGAEQ2FshD0c_ZfJCH0D7cBSrmrxko7HUhDRGGftYOH8JSKQV7ggtwXKwBDcFGbuX_usA9hJJi6djpScTOCOfc1HVLUdSnFGyJckdFYlB2C3COVDQeBkKQYoxbPcnUIjvSyTsYE1_elRzlG0L-kdIGuBD_EiJhrM3enGk3AHmYYUvSiiw53WxmlkofGFCmUiZVSiMvqeU_COSwvaiq8TMSkFO3pXKx2ZlVqnky5IKtIJROrNU8qVJZWJlVqkUy5JKLcqmrWeWSrE0qUyszCSV23jRRhu_wHzFeLamdUkprZNyxVe0yCitShbW6ariVcEzuq54vS7qskpYlfOizNia8bLAuArz7UXzO-TULbbtj_ApiBAr8vIVnrUHOwiFO-jpjIr373tLsQ8IUf9xy0ZCZNeBBd3A2AmmFsjDgGzThChxARuZPOAj0NQIJexo-7N0_u4G8TpajdHe9DEGVyH5d6nBTZsPsx9f8s2fwjVOvUd8kqavfWgDKwTtpA-TzXgY2V-IQz7L1h-DM0fnCULHbAL8iYONiW63fw){ target=_blank }

*The code: studies/four_tests.py (bending: all four calculators for the Sun, the flow model for the hole), against
exact general relativity in engine/exact.py.*

!!! example "Going further"
    - [Results](../../tools/results.md): the runs behind this page.
    - [References: one body](../../references/references.md#one-body-the-exact-results-it-is-checked-against): the exact results the simulation is checked against.
