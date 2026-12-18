# White Holes

!!! note "Reader's note"
    This page is an aside. White holes are a curiosity of the theory, and nothing later depends on them, so it can be
    skipped without missing anything in the main discussion.

!!! abstract "Key points"
    - A white hole is a black hole with time run backwards: space flows out of it.
    - Gravity near a white hole still pulls inward, and a traveller's signals arrive just as they would from a black hole.

## Why white holes have to exist, in theory

The laws of physics, as far as we know them, don't care which way time runs. Film almost any motion and run the film
backwards, and what you see is also a motion the laws allow. A ball bouncing under gravity is the simplest example:

![A ball bouncing to the right in three equal bounces, and the same film run backwards: the ball bouncing to the left along the same arcs. One arrowhead on each path shows which way the ball is going, and gravity pulls down in both](images/bounce.svg)

*The same bounces, filmed and then run backwards. Gravity pulls down in both.*

The picture ignores friction and the energy lost at each bounce, so every bounce is as high as the last. Run
backwards, the ball follows the same arcs the other way, and that is a perfectly good motion. In particular, gravity
still pulls *down*: the ball still slows as it rises and speeds up as it falls. Gravity is attractive whichever way the
film runs.

General relativity is the same: run any of its solutions backwards and you get another solution. So what is a black
hole, run backwards?

![A black hole, with space flowing in and a traveller crossing the horizon inwards; and the same film run backwards, with space flowing out and the traveller crossing the horizon outwards](images/reverse.svg)

*A black hole, and the same film run backwards: space flows out, and the traveller comes out through the horizon.*

The film shows things coming *out* of the horizon, and a black hole can't do that: nothing that crosses its horizon
ever comes back. So the reversed film isn't a black hole at all. It is a different object, which the theory has to
allow, because its laws run both ways: a **white hole**.

## The general relativistic view

In general relativity, a white hole is the time reverse of a black hole. Nothing can enter it: its horizon can only be
crossed outward. Everything inside it must leave.

Outside the horizon, a white hole is indistinguishable from a black hole of the same mass. Schwarzschild's solution
outside the horizon is the same whichever way time runs, so a white hole attracts. A planet would orbit it exactly
as it would orbit a black hole, light passing it bends the same way, and anything let go near it falls towards it.

This is where it becomes hard to picture. Something falling towards a white hole is pulled towards it, harder and harder
the closer it gets: the force needed to hold still against the pull grows without limit near the horizon, just as for a
black hole. Yet nothing from outside can ever cross the horizon. In the white hole's own time, the falling object gets
closer and closer, pulled ever harder, and never arrives. Something is pulling it in, and something is stopping it, and
the usual picture of gravity as a force says nothing about what.

## The flow model's view

In flowing space, a white hole is a black hole with the flow reversed. Space flows *out* of it at the escape speed,
$u = \sqrt{2GM/r}$: at the speed of light at the horizon, faster inside, and slower further out.

![Space flowing out of a white hole in all directions, faster closer in, with green arrows of g pointing back in. On the right, something falling in from far away: at 4 Schwarzschild radii space flows out at 0.5c and the faller moves in through it at 0.8c, its clock at 0.6; at 2, 0.71c and 0.943c, clock 0.33; at 1.1, 0.953c and 0.999c, clock 0.05; at the horizon space flows out at c, and the faller can't make headway: its clock has stopped](images/outflow.svg)

*Space flows out of a white hole, but its pull, g, still points in. A faller moves in through the outflowing space faster and faster, and its clock slows towards a stop at the horizon.*

This picture is much easier to understand:

- **The white hole still attracts.** Space leaves the hole at the speed of light, and slows as it climbs, like a ball
  thrown upwards at exactly the escape speed. Its slowing down is an acceleration pointing back towards the hole: $g$,
  at $GM/r^2$, the same as a black hole's. Anything that isn't being pushed falls back towards the hole.
- **A falling body moves into faster and faster space.** Something falling in from far away is moving against the
  flow. To make any headway, it has to move inwards *through* space faster than the space carries it out. The closer it
  gets, the faster the space coming out to meet it, so the faster it has to move through it. As seen from far away,
  its progress slows to a crawl.
- **Its clock runs slower and slower.** This is where the [mechanics of the model](mechanics/four-clocks.md)
  come in: a clock moving through its space at $w$ runs at $\sqrt{1 - w^2/c^2}$. The faller's speed through space is
  the escape speed added to the flow's, relativistically, $w = 2u/(1 + u^2/c^2)$. Near the horizon $u$ approaches
  $c$, so $w$ approaches $c$ too, and the faller's clock runs slower and slower.

| Distance ($r_s$) | Space flows out at | The faller moves in through it at | Its clock runs at |
| --- | --- | --- | --- |
| 20 | $0.224c$ | $0.426c$ | 0.905 |
| 4 | $0.5c$ | $0.8c$ | 0.6 |
| 2 | $0.707c$ | $0.943c$ | 0.333 |
| 1.1 | $0.953c$ | $0.9989c$ | 0.048 |
| 1.01 | $0.995c$ | $0.99999c$ | 0.005 |

At the horizon itself space flows out at $c$, and nothing can move through space faster than that. The faller is in
the position of light trying to leave a black hole: it holds still, however hard it tries. It is pulled in, because
the space around it is falling back, and it is stopped, because it can't overtake the space coming out. There's no
contradiction, and no force doing two things at once.

A spacetime diagram of the same fall, drawn in each hole's own time, shows it. Into the black hole the faller moves with
the space and crosses the horizon; into the white hole it moves against it, and in the white hole's time it creeps
towards the horizon for ever. The player below draws it from two simulated falls. Each hole is at the right-hand
edge, so the faller moves from left to right:

<iframe src="../../viewer/index.html?player&state=z7VPfj9MwDP5XpvDa9treftz1DRBIiENIgA6h0zRlrbsGsmRK0vbK1P8dO-02OG0S4oEHxKRt9ufks53P3rOGZUnAGgGtZdnDnplakfHAouiK7KtKS3jHdydjtZY8_xaVtZTRV6sVC9jF0HIZsJ2BEin3rFbCsWwaMFvp9rXULctKLi2MgABZvIXuCG51ASxjTmwBU-TuExmZMzWcGO6EAvsz-FI_Ab7cc1kTNLIa2EnefdwBFEg-Q2YJG1DFC_2Ifi61xUDANkbXuzsfGdh6umpr6Xwrvk9klKs0Tudhkobx7SpNw9k8nKVRbhs61Agr1vJUszNcbCp3LMVxhfyOjuJTHVGWKXw_7FhLbQ6OdR0xsYLbCgvEarCyU1fcGN3e_-p-PrrarIV71YDpvNiey7ex06Q1e5byxU0xx7atlgLbH3MKtcGkS0xmQULuBJWJo4HXVo94mv47r7F_rkOtlSgKUO8pKdFjuBWFq1D6vh9GDdEwvZ6n85g-URyQeXN78Oi7mE7T5IAgxRofnLKQHsxVMClR_olQTk_IownEimhY3igHpuESzyFSauknbWzJ9-GlPythMgunsxBTkoQBK0RZggGVg2-kD35rP9pKODi_H09D_-p--D4v7Mf1__34a_uhazfR5R9uyFkRxw1JLmwIVsLxIRrUIsbR4R2YYbbxB5vbDH8255KbwXatsG6EgW8HK9e42LW_il55muQxOMiDr2iFQ9HiaEFyfMesSTTDI0JR3c9J5vHSgHxAyTzQ9z8A" width="100%" height="520" loading="lazy" title="The same fall against each hole's own time, over its lines of flowing space and its light cones"></iframe>

*Distance from the hole across, and time up, each in its own hole's time. Left, the black hole. Right, the white
hole. The thin lines are flowing space, the small cones show which ways light can go from each point, and the dotted
line is the horizon. The faller (blue) is $2.5\,r_s$ from each hole at $t = 0$. Into the black hole it crosses the
horizon after 83 s and reaches the centre after 111 s. Towards the white hole it has only reached $1.29\,r_s$ after
254 s.*
[Open full screen](../../viewer/index.html?state=z7VPfj9MwDP5XpvDa9treftz1DRBIiENIgA6h0zRlrbsGsmRK0vbK1P8dO-02OG0S4oEHxKRt9ufks53P3rOGZUnAGgGtZdnDnplakfHAouiK7KtKS3jHdydjtZY8_xaVtZTRV6sVC9jF0HIZsJ2BEin3rFbCsWwaMFvp9rXULctKLi2MgABZvIXuCG51ASxjTmwBU-TuExmZMzWcGO6EAvsz-FI_Ab7cc1kTNLIa2EnefdwBFEg-Q2YJG1DFC_2Ifi61xUDANkbXuzsfGdh6umpr6Xwrvk9klKs0Tudhkobx7SpNw9k8nKVRbhs61Agr1vJUszNcbCp3LMVxhfyOjuJTHVGWKXw_7FhLbQ6OdR0xsYLbCgvEarCyU1fcGN3e_-p-PrrarIV71YDpvNiey7ex06Q1e5byxU0xx7atlgLbH3MKtcGkS0xmQULuBJWJo4HXVo94mv47r7F_rkOtlSgKUO8pKdFjuBWFq1D6vh9GDdEwvZ6n85g-URyQeXN78Oi7mE7T5IAgxRofnLKQHsxVMClR_olQTk_IownEimhY3igHpuESzyFSauknbWzJ9-GlPythMgunsxBTkoQBK0RZggGVg2-kD35rP9pKODi_H09D_-p--D4v7Mf1__34a_uhazfR5R9uyFkRxw1JLmwIVsLxIRrUIsbR4R2YYbbxB5vbDH8255KbwXatsG6EgW8HK9e42LW_il55muQxOMiDr2iFQ9HiaEFyfMesSTTDI0JR3c9J5vHSgHxAyTzQ9z8A){ target=_blank }

### Light near a white hole

The same flashes as on the [Black Holes](black-holes.md) page, sent by the faller at $3$, $1.5$ and $1.1\,r_s$, each
followed for $0.4\,r_s/c$ (16.9 s):

<iframe src="../../viewer/index.html?player&state=z7dtNj5s4HAbwrzLyXoFi3sLktl1VbaVKlXqtRhEBk3jHg0fYJI1G-e5rOy-dcbLlsm1nxXOZOECM_TPS8Ej-P5ENmdOAbDjbKjL_-kT6obONrySK3tj2m6Wo6vsPUrDnzUUrKrVmKmoHIaK_lexIQH54-u4uII89a03nT0St5fZj11ZCfOHdyhzS_cACItiKdc1b-Y3MSS2kYo3pddXL4fGTO3O6rpZCDv3b3V9C1veng_ds5_3S3sVd8qXSzNzE3E-xfUB6pgah3UDcOO04FkmcFCFNQkoXlIY0D7M4qtXGXrThii8FO91I6b7iq7U-dhgQXXVmdNpeaiZ6PkrmnZn9YbT96YvSO9sTaaxPQ8xozLzU-UeyX3L9bsP6nVsWd7Ub6KO0q0L-oMuqnVV2clJwM8ljr0bRdHtnulNMsFpzOxCziOZni2_mavu5c2vgOE-jWfOmYd1ne1PbvTm95Y1ek3lmenI28SKO_y82ZV0uy_xn2TwToRDxRBKIeCIpRDyRDCKeSA4RT6SAiCcyg4gnUkLEE7mFyEsRindWXwTvrC9EKHLNpQieEV8EucYXQa7xRZBrfBHkGl8EucYXuZZr6KRFSoh4IrcQeSlyNddMW4RC5LlIcj3XTFsEz4gvkkDEE0kh4olkEPFEcoh4IgVEPBHkGl8EucYXQa7xRJBrLkTwzvpCJEWuuRTBM-KLINf4Isg1vghyjS-CXOOLINf4Isg1vghyjS-CXOOJINdciOCd9SCyPxRdmXaYzsqYFnGapVGSZHEc50FO4zShRVakaZQnWRDSYpZlZZFRmkazWT4r0uDykLnpsqrv7Y1tsRTRa3bTCrm94Z2WN_bbWprBGzH-wD52mvWbSpjrzJFWCnPh2c5Njdk-_AopGibmX0ESJnmY37p1C0jD25b1rKvZcbWvlJFt11yzQxnZ9-bVMrIfnr4oI3vfVxuud-dH5rVXlhm6uHyNz3tSzcqm-K2VZa_W5rdVlkEkgchIZRlEMoiMVJZBpIDISGUZREqIjFSWTV6E4p11rLJs4iIUuWa8sgwiyDVjlWUQQa4ZqyyDCHLNWGUZRJBrxirLJi-CXDNaWTZxkQS5ZryyDCLINWOVZRBBrhmrLIMIcs1YZRlEkGvGKssmL4JcM1pZNlWRX7oDUw76Rrb_9R7MWZjH_7IH04ykMjYbswBxQES1Y73DXZk_lq6uRNUf2nrLlT4eZtXDoVXLTsvB_cY9O3L7iXdMnU-emsPhg7s9l3_2vdyq50eOuzCfjjsrzWTC8GHQbhelWQ7ltm7S8-5AGiVmEI_MTpvu9_t_AA" width="100%" height="480" loading="lazy" title="Flashes of light near a black hole and a white hole"></iframe>

*Left: the black hole's flashes, as on the Black Holes page. Right: the white hole's. The grey rings are space itself,
moving at a speed chosen for the picture: falling into the black hole, and flowing out of the white hole. The faller's path is
coloured by how fast its clock runs, from green for the flow's own time to red for the slowest, and its flashes are
grey. Falling into the black hole, its clock keeps exactly the flow's time, so its path stays green as it falls through
the horizon. Towards the white hole it only creeps in, and its path turns red as its clock slows. Each of the white hole's
flashes is carried outward by the flow (grey arrows), while $g$ (dark arrows) points back in. Close to the horizon,
even the ray sent straight in barely moves.*
[Open full screen](../../viewer/index.html?state=z7dtNj5s4HAbwrzLyXoFi3sLktl1VbaVKlXqtRhEBk3jHg0fYJI1G-e5rOy-dcbLlsm1nxXOZOECM_TPS8Ej-P5ENmdOAbDjbKjL_-kT6obONrySK3tj2m6Wo6vsPUrDnzUUrKrVmKmoHIaK_lexIQH54-u4uII89a03nT0St5fZj11ZCfOHdyhzS_cACItiKdc1b-Y3MSS2kYo3pddXL4fGTO3O6rpZCDv3b3V9C1veng_ds5_3S3sVd8qXSzNzE3E-xfUB6pgah3UDcOO04FkmcFCFNQkoXlIY0D7M4qtXGXrThii8FO91I6b7iq7U-dhgQXXVmdNpeaiZ6PkrmnZn9YbT96YvSO9sTaaxPQ8xozLzU-UeyX3L9bsP6nVsWd7Ub6KO0q0L-oMuqnVV2clJwM8ljr0bRdHtnulNMsFpzOxCziOZni2_mavu5c2vgOE-jWfOmYd1ne1PbvTm95Y1ek3lmenI28SKO_y82ZV0uy_xn2TwToRDxRBKIeCIpRDyRDCKeSA4RT6SAiCcyg4gnUkLEE7mFyEsRindWXwTvrC9EKHLNpQieEV8EucYXQa7xRZBrfBHkGl8EucYXuZZr6KRFSoh4IrcQeSlyNddMW4RC5LlIcj3XTFsEz4gvkkDEE0kh4olkEPFEcoh4IgVEPBHkGl8EucYXQa7xRJBrLkTwzvpCJEWuuRTBM-KLINf4Isg1vghyjS-CXOOLINf4Isg1vghyjS-CXOOJINdciOCd9SCyPxRdmXaYzsqYFnGapVGSZHEc50FO4zShRVakaZQnWRDSYpZlZZFRmkazWT4r0uDykLnpsqrv7Y1tsRTRa3bTCrm94Z2WN_bbWprBGzH-wD52mvWbSpjrzJFWCnPh2c5Njdk-_AopGibmX0ESJnmY37p1C0jD25b1rKvZcbWvlJFt11yzQxnZ9-bVMrIfnr4oI3vfVxuud-dH5rVXlhm6uHyNz3tSzcqm-K2VZa_W5rdVlkEkgchIZRlEMoiMVJZBpIDISGUZREqIjFSWTV6E4p11rLJs4iIUuWa8sgwiyDVjlWUQQa4ZqyyDCHLNWGUZRJBrxirLJi-CXDNaWTZxkQS5ZryyDCLINWOVZRBBrhmrLIMIcs1YZRlEkGvGKssmL4JcM1pZNlWRX7oDUw76Rrb_9R7MWZjH_7IH04ykMjYbswBxQES1Y73DXZk_lq6uRNUf2nrLlT4eZtXDoVXLTsvB_cY9O3L7iXdMnU-emsPhg7s9l3_2vdyq50eOuzCfjjsrzWTC8GHQbhelWQ7ltm7S8-5AGiVmEI_MTpvu9_t_AA){ target=_blank }

| Flash from ($r_s$) | Space flowing out at | Rays ending further out than they started |
| --- | --- | --- |
| 3 | $0.577c$ | 9 of 12 |
| 1.5 | $0.816c$ | 9 of 12 |
| 1.1 | $0.953c$ | 11 of 12 |

## Just like a black hole

Here is the surprising part. To the faller, and to an observer far away, a fall into a white hole looks *exactly* the
same as a fall into a black hole.

The simulation repeats the [Black Holes](black-holes.md) fall with the flow reversed. The traveller passes the observer
at $17\,r_s$ at $t = 0$, falling in from rest far away, and sends a light signal straight back out every 75 seconds
of its own time, the last 1.1 seconds before the black hole's traveller crosses its horizon. Black hole on the left, white hole on the right:

<iframe src="../../viewer/index.html?player&state=z7dpdT9swFAbgv1J5F7tpSpyvpr2DadMmIU3abiYhVLmJ23o1cWcnLRXiv-84_QDlgMYNAsa5KU6cxCePi2Twe8PWbMz7bK3kxrHxxQ2zTeUbF2wwOPHtk6kWxfKr0fJ-czITWg9mDXz8dqZiffZ43-Vln62snMFjb5j80wh96layqNkYLnSyz9zCbL5oszmesHItrZO_2Li2DRxrOZdVeWau2ZgV2jhZwoBza5rVedtzuK4w2jT2bPtJm2J5OLmU286dfrz2kh-ilm4_6q0f1jW6bsv0rzCJwigLeBRwPuE84GkQ54PCrX3_Wjk11fIwhqutUPPF3SvVooLCan8pCBzPsnEFLLtC7eHA1Vv_JFYKt4D6oBB4JXe8ydipqj8DyLadqfbqtsaVcZPr3kkPnnrBPvCpmA2FfzujFbzl_tmqmsPDL-GhTmpAV74cmN32ZuZL8tPTWh7qWaiylNV3P6z_JkD3RpX1go0TeIqHsWLL3xZOXuTTPH0OnDuSiEi6JDGRdEkSIumSpETSJcmIpEsyJJIuSU4kXZLRAySj903CQzJBJpxMkElEJsgkJhNkkpAJMknJBJlkZIJMhmSCTHIyQSa0jsX_X6N1LDahdSw2oXUsNqF1LDahdSw2oXUsNnlgHZuE79TETJ20UMKTSA7buy9vEolhXmbPYnK72zyHdsDzURjmYRTF4SDpR2nKszCPQ879YRBH4SAMeZwkyTDO-kl7zHOehvEozmCcqSiWfiy_n81-tgXJsrfblP7oerJaK2uqKy8Hpakr-a2qYTKEhsvhzMzodg99_277-6Hv3l42DyL4CyQKojRIh-189VmpZjNpZVXI_SQ_kAHYLFQtdxmAuybOADze959kAIAuzF7vr_7zfc2fkgF45TgvkQEgEpQBIBKUASASlAEgEpQBIBKUASASlAEgEpQBIBKcAfAmQ8oAkMk_MgBkgjMAZIIzAGSCMwBkgjMAZIIzAGSCMwBkgjMAZIIzAGSCMwBkgjMAZIIzAGSCMwBkgjMAZIIzAO_X5G3udw-DZPTIfjdUIoBiDephn2mxlbYVncOHlyqEFnbXrjfK1fvTUlztWoWpatO09_gvDNR0rirpjp2HZrP7oSpf36m1ZuPun_kBk9OeuL39Cw" width="100%" height="480" loading="lazy" title="Falling into a black hole and into a white hole"></iframe>

*Distance from the hole across, with each hole at the right, and time up, each in its own hole's time. The traveller's path is
coloured by how fast its clock runs, from green for the flow's own time to red for the slowest. On the left, falling
into the black hole, its clock keeps exactly the black hole's time all the way in, so its path stays green. On the
right, its path starts green and turns red as it nears the white hole's horizon and its clock slows towards a stop.
Grey: its signals, back out to the observer at $17\,r_s$. Into the black hole the
traveller crosses the horizon; into the white hole it never does, but its signals arrive at the same times. The two
play on one clock, so pressing Play shows the signals reaching the observer together.*
[Open full screen](../../viewer/index.html?state=z7dpdT9swFAbgv1J5F7tpSpyvpr2DadMmIU3abiYhVLmJ23o1cWcnLRXiv-84_QDlgMYNAsa5KU6cxCePi2Twe8PWbMz7bK3kxrHxxQ2zTeUbF2wwOPHtk6kWxfKr0fJ-czITWg9mDXz8dqZiffZ43-Vln62snMFjb5j80wh96layqNkYLnSyz9zCbL5oszmesHItrZO_2Li2DRxrOZdVeWau2ZgV2jhZwoBza5rVedtzuK4w2jT2bPtJm2J5OLmU286dfrz2kh-ilm4_6q0f1jW6bsv0rzCJwigLeBRwPuE84GkQ54PCrX3_Wjk11fIwhqutUPPF3SvVooLCan8pCBzPsnEFLLtC7eHA1Vv_JFYKt4D6oBB4JXe8ydipqj8DyLadqfbqtsaVcZPr3kkPnnrBPvCpmA2FfzujFbzl_tmqmsPDL-GhTmpAV74cmN32ZuZL8tPTWh7qWaiylNV3P6z_JkD3RpX1go0TeIqHsWLL3xZOXuTTPH0OnDuSiEi6JDGRdEkSIumSpETSJcmIpEsyJJIuSU4kXZLRAySj903CQzJBJpxMkElEJsgkJhNkkpAJMknJBJlkZIJMhmSCTHIyQSa0jsX_X6N1LDahdSw2oXUsNqF1LDahdSw2oXUsNnlgHZuE79TETJ20UMKTSA7buy9vEolhXmbPYnK72zyHdsDzURjmYRTF4SDpR2nKszCPQ879YRBH4SAMeZwkyTDO-kl7zHOehvEozmCcqSiWfiy_n81-tgXJsrfblP7oerJaK2uqKy8Hpakr-a2qYTKEhsvhzMzodg99_277-6Hv3l42DyL4CyQKojRIh-189VmpZjNpZVXI_SQ_kAHYLFQtdxmAuybOADze959kAIAuzF7vr_7zfc2fkgF45TgvkQEgEpQBIBKUASASlAEgEpQBIBKUASASlAEgEpQBIBKcAfAmQ8oAkMk_MgBkgjMAZIIzAGSCMwBkgjMAZIIzAGSCMwBkgjMAZIIzAGSCMwBkgjMAZIIzAGSCMwBkgjMAZIIzAO_X5G3udw-DZPTIfjdUIoBiDephn2mxlbYVncOHlyqEFnbXrjfK1fvTUlztWoWpatO09_gvDNR0rirpjp2HZrP7oSpf36m1ZuPun_kBk9OeuL39Cw){ target=_blank }

| Signal sent (traveller's clock, s) | From ($r_s$) | Sent, black hole's time (s) | Sent, white hole's time (s) | Arrives at $17\,r_s$, black hole (s) | Arrives, white hole (s) |
| --- | --- | --- | --- | --- | --- |
| 150 | 16.13 | 150 | 169.3 | 198.86 | 198.86 |
| 600 | 13.36 | 600 | 684.9 | 807.44 | 807.44 |
| 1050 | 10.27 | 1050 | 1218.4 | 1442.40 | 1442.40 |
| 1500 | 6.61 | 1500 | 1790.8 | 2130.15 | 2130.15 |
| 1875 | 2.39 | 1875 | 2400.1 | 2859.87 | 2859.87 |
| 1950 | 1.03 | 1950 | 2860.0 | 3352.30 | 3352.30 |

*(Both simulations agree with exact general relativity to within a hundredth of a second.)*

- **For the traveller**, nothing is different. Its clock reads the same at each distance in both. Into the black hole
  it crosses the horizon at **1951.1 s**; into the white hole, by $t = 4000$ s of the white hole's time it is
  $4\times10^{-8}\,r_s$ from the horizon, its clock reads **1951.1 s**, and it is running at $2\times10^{-8}$ of the
  white hole's time.
- **For the observer**, nothing is different either. Each signal arrives at the same time, to a hundredth of a
  second: further and further apart, until they fade away. The last, sent 1.1 seconds before the black hole's
  traveller crosses its horizon, arrives 23 minutes later from both holes.

The two holes differ only in their own time, which is a choice of how to set clocks that are far apart. The black
hole's is the time kept by clocks falling in with its space; the white hole's, by clocks carried out with its space.
What the traveller's clock reads, and when each signal arrives, doesn't depend on that choice, and is the same.
The white hole's time never reaches the moment when the traveller's clock reads 1951.1 s, although the traveller's own
clock does reach it, so the white hole's time cannot show what happens to the traveller after that.

A white hole beside a black hole is tried in
[One Time or Many](../rabbit-holes/one-time-or-many.md#a-white-body-beside-a-black-body). There
the two bodies' times cannot be made to agree where their regions meet, and paths still come out the same.

*The code: studies/white_holes.py (the fall and the flashes, checked against exact general relativity in the white
hole's time), studies/black_holes.py and studies/hole_maps.py (the two falls in the player with light cones, each
checked against exact general relativity); the diagrams: scripts/draw_diagrams.py.*
