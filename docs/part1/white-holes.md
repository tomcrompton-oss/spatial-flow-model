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

<iframe src="../../viewer/index.html?player&state=z7VPbjtMwEP2Vyrym2ST0sps3QCAhFiEBWoRWVeUmk8bg2pHtJBuq_PvOOGkLe9EiHnhAVGo7c2yfuZyZPWtYGgesEdBall7vmakVGdcsDM_IPiu1hPe8OhnrjeTZ97CopQy_Wa1YwB49Wq0CVhkokHLPaiUcS2cBs6Vu30jdsrTg0sIICJD5O-iO4E7nwFLmxA4wROY-k5E6U8OJ4VIosD-Dr_Qd4OsVlzVBI6uBSvLuUwWQI_kcmSVsQeUv9Q36mdQWDwK2NbquLv3JwNbTU1tL50vxdSKjXCdRspjGyTS6WMfz6Ww-jaIwsw1daoQVG3nK2RkutqU7puK4Qn5HV7FVR5SlCvuHFWupzcGxriMmlnNbYoKYDWZ2qoobo9urX90vR1ebjXCvGzCdF9tz-TIqTVqzZwlfnucLLNtqKbD8MaZQWwy6wmAWJGROUJo4GvhsfYO36b_zGvt2HXItRZ6D-kBBiR6PW5G7EqXv-2HUEJ0mzxfJIqJPGAVknl8cPPouZ7MkPiBIscGGUxTSg7kSJgXKPxHK6Ql5NIGYEQ3LW-XANFziPUQKLf2kjSX5Orz0T0sYsFwUBRhQGfhC-uC39qMthYOH9-Pu0b-6H77OR5ob_9-Pv7YfunYTXfzhhjwt4v0NwUw4NqJBLSIcHd6BGWYbf7C47fBnMy65GWzXCutGGPhusDKNi137p-gVp0keDwd5sItWOBQtCpckxw-MGodzvCIU5f2CZB4fDchHlMwDfX8L" width="100%" height="520" loading="lazy" title="The same fall against each hole's own time, over its lines of flowing space and its light cones"></iframe>

*Distance from the hole across, and time up, each in its own hole's time. Left, the black hole. Right, the white
hole. The thin lines are flowing space, the small cones show which ways light can go from each point, and the dotted
line is the horizon. The faller (blue) is $2.5\,r_s$ from each hole at $t = 0$. Into the black hole it crosses the
horizon after 78 s and reaches the centre after 104 s. Towards the white hole it has only reached $1.29\,r_s$ after
236 s.*
[Open full screen](../../viewer/index.html?state=z7VPbjtMwEP2Vyrym2ST0sps3QCAhFiEBWoRWVeUmk8bg2pHtJBuq_PvOOGkLe9EiHnhAVGo7c2yfuZyZPWtYGgesEdBall7vmakVGdcsDM_IPiu1hPe8OhnrjeTZ97CopQy_Wa1YwB49Wq0CVhkokHLPaiUcS2cBs6Vu30jdsrTg0sIICJD5O-iO4E7nwFLmxA4wROY-k5E6U8OJ4VIosD-Dr_Qd4OsVlzVBI6uBSvLuUwWQI_kcmSVsQeUv9Q36mdQWDwK2NbquLv3JwNbTU1tL50vxdSKjXCdRspjGyTS6WMfz6Ww-jaIwsw1daoQVG3nK2RkutqU7puK4Qn5HV7FVR5SlCvuHFWupzcGxriMmlnNbYoKYDWZ2qoobo9urX90vR1ebjXCvGzCdF9tz-TIqTVqzZwlfnucLLNtqKbD8MaZQWwy6wmAWJGROUJo4GvhsfYO36b_zGvt2HXItRZ6D-kBBiR6PW5G7EqXv-2HUEJ0mzxfJIqJPGAVknl8cPPouZ7MkPiBIscGGUxTSg7kSJgXKPxHK6Ql5NIGYEQ3LW-XANFziPUQKLf2kjSX5Orz0T0sYsFwUBRhQGfhC-uC39qMthYOH9-Pu0b-6H77OR5ob_9-Pv7YfunYTXfzhhjwt4v0NwUw4NqJBLSIcHd6BGWYbf7C47fBnMy65GWzXCutGGPhusDKNi137p-gVp0keDwd5sItWOBQtCpckxw-MGodzvCIU5f2CZB4fDchHlMwDfX8L){ target=_blank }

### Light near a white hole

The same flashes as on the [Black Holes](black-holes.md) page, sent by the faller at $3$, $1.5$ and $1.1\,r_s$, each
followed for $0.4\,r_s/c$ (15.8 s):

<iframe src="../../viewer/index.html?player&state=z7dtPb9s2GAbwrxJwV8nVf4m-dcCwFSgwYNciMGSJttkyYiBSdo3A330knXjN66y6DBmCPJeEpiSK-lEHvQCfB7ZnyzRieykOhi2_PLBxGnzjC1ssPvj2h7Vqu29_aCV-bK42qjU7YRabSanFV6MHFrGfHr69jdj9KDZu8Admdvrwadi0Sv0lh63rsuMkIqbEVgz9r_o7W7JOaSN6N-p21NP953DkfN4pYqMwk7JhqHAnP9IqS7IqTrM44assi7PGtRed2fuT9tLItRJP9zF2bOV2Z9nSXWhch20HN771p7qpXnrZcnDzj1inlR6ffhh79COx3j9hz9xs3MzM5SI9rqX9bS_GY4ANZ4eJ3mvvyn7J2rrpK_dgRivpHvBxVOfghr11wxmhRGeln4hbBnfZ6rs72_8_BsUA8jSbnex7Mfzpb-qH99cHkWSVJG9FRKyrJi9eQSSFCBHJIEJEcogQkQIiRKSECBGpIEJEaogQkQYiRIRD5LlIim9WKoJv1mciKeqaaxG8I1QEdQ0VQV1DRVDXUBHUNVQEdQ0VQV1DRVDXUBHUNUQEdc2VCL5Zn4lkqGuuRfCOUBHUNVQEdQ0VQV1DRVDXUBHUNVQEdQ0VQV1DRVDXEBHUNVci-GZ9JpK_obqmacuub15BJIUIEckgQkRyiBCRAiJEpIQIEakgQkRqiBCRBiJE5KW6Jn_PIi_WNe9bJIVIEDmdw1KuHed1k6RVkhf5IsuKJEnKqEyTPEurosrzRZkVUZxWdVE0VZE6rLou6yqPrrvcTddt983f2IecmN2Jm43Shxs5WH3jf-20m7wTk3fi02DFuG-VO8_1bLRyJ17swqMJPwbNRaVxVod1K-OSh3WLWC83GzGKoROPq_1C_Ouwk1ac41__NF-Mf_308FX86_ex3Ut7vLwyr5MI40iEvQWR_zURxpEIg8hMIowjEQaRmUQYRyIMIjOJMI5EGERmEmEciTCIzCTCOBJhEJlJhHEkwiAykwjjSIRBZCYRxpEIg8hMIowjEQaRmUQYRyIMIjOJMI5EGERmEmEciTCIzCTCOBJhEJlJhHEkwiAykwjjSIRBZCYRxpEIg8hMIuw9irzqzkk92Ru9-a_3TtZxmfzL3kk3k9bZ7N0CJBFT7VGMAXfr_ni6rlXteG7bgzT2sVu0d-dWpwerp3BNeHf04bMchLkcfGpO538y7JX8OI76YH7sedw9-RDejMndkMXx3WTDvkm3HCZsuXSrf5C93bnWInOTuBf-sdPT6fQ3" width="100%" height="480" loading="lazy" title="Flashes of light near a black hole and a white hole"></iframe>

*Left: the black hole's flashes, as on the Black Holes page. Right: the white hole's. The grey rings are space itself,
moving at a speed chosen for the picture: falling into the black hole, and flowing out of the white hole. The faller
(blue) falls through the black hole's horizon, but only creeps in towards the white hole's. Each of the white hole's
flashes is carried outward by the flow (grey arrows), while $g$ (dark arrows) points back in. Close to the horizon,
even the ray sent straight in barely moves.*
[Open full screen](../../viewer/index.html?state=z7dtPb9s2GAbwrxJwV8nVf4m-dcCwFSgwYNciMGSJttkyYiBSdo3A330knXjN66y6DBmCPJeEpiSK-lEHvQCfB7ZnyzRieykOhi2_PLBxGnzjC1ssPvj2h7Vqu29_aCV-bK42qjU7YRabSanFV6MHFrGfHr69jdj9KDZu8Admdvrwadi0Sv0lh63rsuMkIqbEVgz9r_o7W7JOaSN6N-p21NP953DkfN4pYqMwk7JhqHAnP9IqS7IqTrM44assi7PGtRed2fuT9tLItRJP9zF2bOV2Z9nSXWhch20HN771p7qpXnrZcnDzj1inlR6ffhh79COx3j9hz9xs3MzM5SI9rqX9bS_GY4ANZ4eJ3mvvyn7J2rrpK_dgRivpHvBxVOfghr11wxmhRGeln4hbBnfZ6rs72_8_BsUA8jSbnex7Mfzpb-qH99cHkWSVJG9FRKyrJi9eQSSFCBHJIEJEcogQkQIiRKSECBGpIEJEaogQkQYiRIRD5LlIim9WKoJv1mciKeqaaxG8I1QEdQ0VQV1DRVDXUBHUNVQEdQ0VQV1DRVDXUBHUNUQEdc2VCL5Zn4lkqGuuRfCOUBHUNVQEdQ0VQV1DRVDXUBHUNVQEdQ0VQV1DRVDXEBHUNVci-GZ9JpK_obqmacuub15BJIUIEckgQkRyiBCRAiJEpIQIEakgQkRqiBCRBiJE5KW6Jn_PIi_WNe9bJIVIEDmdw1KuHed1k6RVkhf5IsuKJEnKqEyTPEurosrzRZkVUZxWdVE0VZE6rLou6yqPrrvcTddt983f2IecmN2Jm43Shxs5WH3jf-20m7wTk3fi02DFuG-VO8_1bLRyJ17swqMJPwbNRaVxVod1K-OSh3WLWC83GzGKoROPq_1C_Ouwk1ac41__NF-Mf_308FX86_ex3Ut7vLwyr5MI40iEvQWR_zURxpEIg8hMIowjEQaRmUQYRyIMIjOJMI5EGERmEmEciTCIzCTCOBJhEJlJhHEkwiAykwjjSIRBZCYRxpEIg8hMIowjEQaRmUQYRyIMIjOJMI5EGERmEmEciTCIzCTCOBJhEJlJhHEkwiAykwjjSIRBZCYRxpEIg8hMIuw9irzqzkk92Ru9-a_3TtZxmfzL3kk3k9bZ7N0CJBFT7VGMAXfr_ni6rlXteG7bgzT2sVu0d-dWpwerp3BNeHf04bMchLkcfGpO538y7JX8OI76YH7sedw9-RDejMndkMXx3WTDvkm3HCZsuXSrf5C93bnWInOTuBf-sdPT6fQ3){ target=_blank }

| Flash from ($r_s$) | Space flowing out at | Rays ending further out than they started |
| --- | --- | --- |
| 3 | $0.577c$ | 9 of 12 |
| 1.5 | $0.816c$ | 9 of 12 |
| 1.1 | $0.953c$ | 11 of 12 |

## Just like a black hole

Here is the surprising part. To the faller, and to an observer far away, a fall into a white hole looks *exactly* the
same as a fall into a black hole.

The simulation repeats the [Black Holes](black-holes.md) fall with the flow reversed. The traveller passes the observer
at $20\,r_s$ at $t = 0$, falling in from rest far away, and sends a light signal straight back out every minute and a
half of its own time. Black hole on the left, white hole on the right:

<iframe src="../../viewer/index.html?player&state=z7ZlLbxoxEID_CnIPvewS7xPDLZVatVKkSu2lUoSQ2TXgxllTe3cJivjvHS-PRDgRXKIWZS4wfo8_cxjxPZKWjKKAtFKsLBndPhLTVC64Jf3-lYuvpooXd1-1Es_DyYwr1Z818PHb6ooE5PWx8TggSyNmsO0jEX8arq7tUhQ1GcFEKwJiF3r1RenVocOIVhgrfpFRbRpoKzEXVflJP5ARKZS2ooQD50Y3y5tuZDtv4xbaRtXdQS6JSUzjPIzikA4ncRzGLIxov7CtG2-llVMl9kfY2nA5XzwlVfMKtq7dVLjDoZeMKrhYQAqttNk3bL12O5GS2wXkBolAUvawSJuprD_DldYd6252l-NS28lD76oHu96SDzEfsDKHm1mtJNxwt7es5rD5GDa1QgE26dKB9-kWE5eSA9zR2OezkGUpqu_uWPeWbq3DYfg6uiwkYpqzJH1bJDEiOUaSIJJjJCkiOUaSIZJjJDkiOUYyQCTHSBgiOUYyRCReqUaRiccE61efCRawPhOsYH0mWML6TLCG9ZlgEeszeamKjd45E4ZMPCZDZOL9v0aRicckQiYekxiZeEwSZOIxSZGJxyRDJh6T_LKYMJ4VJXsTJput4IU4jNiQUkbjOKH9NIizLMopS2gUuWaYxLRPaZSkaTpI8iDt2hGLMpoMkxzOmfLizp3lnCv52SUkyt5Wu360PVG10ujq3pGD1OS9-FbVwrRcwXTomWnVed7d3XbrYeyZrY3CeNA9VxZmg-65AlLK2UwYURVi98gveOrVQtZi66mfQt9Tvz72X3lqhp76gpD8K0_N0FMjkpOemqGnRiQnPTVDT41ITnpqhp4akZz21Aw9NTI5w1Mz9NTI5AxPzdBTI5MzPDVDT41MzvDUDD01MjnDUzP01MjkDE_N0FN7TIboqZHJGZ76fTK5TCc7CNPhK04WMuGAogXqNCCKr4XpiM7hw5EquOJmG9craetdt-D326jQVa2bbo37wUBON7IS9jC4D5vtl6xcftfG6JV93vMDHqfr2Gz-Ag" width="100%" height="480" loading="lazy" title="Falling into a black hole and into a white hole"></iframe>

*Distance from the hole across, with each hole at the right, and time up, each in its own hole's time. Blue: the traveller. Orange: its signals, back
out to the observer at $20\,r_s$. Purple (black hole only): the signal sent from inside the horizon. Into the black hole the
traveller crosses the horizon; into the white hole it never does, but its signals arrive at the same times. The two
play on one clock, so pressing Play shows the signals reaching the observer together.*
[Open full screen](../../viewer/index.html?state=z7ZlLbxoxEID_CnIPvewS7xPDLZVatVKkSu2lUoSQ2TXgxllTe3cJivjvHS-PRDgRXKIWZS4wfo8_cxjxPZKWjKKAtFKsLBndPhLTVC64Jf3-lYuvpooXd1-1Es_DyYwr1Z818PHb6ooE5PWx8TggSyNmsO0jEX8arq7tUhQ1GcFEKwJiF3r1RenVocOIVhgrfpFRbRpoKzEXVflJP5ARKZS2ooQD50Y3y5tuZDtv4xbaRtXdQS6JSUzjPIzikA4ncRzGLIxov7CtG2-llVMl9kfY2nA5XzwlVfMKtq7dVLjDoZeMKrhYQAqttNk3bL12O5GS2wXkBolAUvawSJuprD_DldYd6252l-NS28lD76oHu96SDzEfsDKHm1mtJNxwt7es5rD5GDa1QgE26dKB9-kWE5eSA9zR2OezkGUpqu_uWPeWbq3DYfg6uiwkYpqzJH1bJDEiOUaSIJJjJCkiOUaSIZJjJDkiOUYyQCTHSBgiOUYyRCReqUaRiccE61efCRawPhOsYH0mWML6TLCG9ZlgEeszeamKjd45E4ZMPCZDZOL9v0aRicckQiYekxiZeEwSZOIxSZGJxyRDJh6T_LKYMJ4VJXsTJput4IU4jNiQUkbjOKH9NIizLMopS2gUuWaYxLRPaZSkaTpI8iDt2hGLMpoMkxzOmfLizp3lnCv52SUkyt5Wu360PVG10ujq3pGD1OS9-FbVwrRcwXTomWnVed7d3XbrYeyZrY3CeNA9VxZmg-65AlLK2UwYURVi98gveOrVQtZi66mfQt9Tvz72X3lqhp76gpD8K0_N0FMjkpOemqGnRiQnPTVDT41ITnpqhp4akZz21Aw9NTI5w1Mz9NTI5AxPzdBTI5MzPDVDT41MzvDUDD01MjnDUzP01MjkDE_N0FN7TIboqZHJGZ76fTK5TCc7CNPhK04WMuGAogXqNCCKr4XpiM7hw5EquOJmG9craetdt-D326jQVa2bbo37wUBON7IS9jC4D5vtl6xcftfG6JV93vMDHqfr2Gz-Ag){ target=_blank }

| Signal sent (traveller's clock, s) | From ($r_s$) | Sent, black hole's time (s) | Sent, white hole's time (s) | Arrives at $20\,r_s$, black hole (s) | Arrives, white hole (s) |
| --- | --- | --- | --- | --- | --- |
| 180 | 18.97 | 180 | 199.5 | 232.73 | 232.73 |
| 720 | 15.67 | 720 | 805.8 | 943.67 | 943.67 |
| 1260 | 11.98 | 1260 | 1430.3 | 1682.67 | 1682.67 |
| 1800 | 7.59 | 1800 | 2094.7 | 2477.93 | 2477.93 |
| 2250 | 2.43 | 2250 | 2793.1 | 3315.71 | 3315.71 |

*(Both simulations agree with exact general relativity to within a ten-thousandth of a second.)*

- **For the traveller**, nothing is different. Its clock reads the same at each distance in both. Into the black hole
  it crosses the horizon at **2323.3 s**; into the white hole, by $t = 4000$ s of the white hole's time it is
  $2\times10^{-6}\,r_s$ from the horizon, its clock reads **2323.3 s**, and it is running at less than a millionth of
  the white hole's time.
- **For the observer**, nothing is different either. Each signal arrives at the same time, to a thousandth of a
  second: further and further apart, until they fade away. The black hole's traveller sends one more signal, from
  inside its horizon, which never arrives. The white hole's traveller never sends it, because its clock never reaches
  2340 s.

The two holes differ only in their own time, which is a choice of how to set clocks that are far apart. The black
hole's is the time kept by clocks falling in with its space; the white hole's, by clocks carried out with its space.
What the traveller's clock reads, and when each signal arrives, doesn't depend on that choice, and is the same.
The white hole's time never reaches the moment when the traveller's clock reads 2323.3 s, although the traveller's own
clock does reach it, so the white hole's time cannot show what happens to the traveller after that.

A white hole beside a black hole is tried in [A White Body Beside a Black Body](../seams/white-and-black.md). There
the two bodies' times cannot be made to agree where their regions meet, and paths still come out the same.

*The code: studies/white_holes.py (the fall and the flashes, checked against exact general relativity in the white
hole's time), studies/black_holes.py and studies/hole_maps.py (the two falls in the player with light cones, each
checked against exact general relativity); the diagrams: scripts/draw_diagrams.py.*
