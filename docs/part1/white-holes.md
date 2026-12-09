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
towards the horizon for ever:

![The same fall drawn against each hole's own time. Left, a black hole: lines of space fall in, the light cones tip inward, and the faller crosses the horizon and reaches the centre. Right, a white hole: lines of space flow out, the light cones tip outward, the inward edge is vertical at the horizon, and the faller bends up towards the horizon without reaching it](images/whitetime.svg)

*The same fall against each hole's own time. Into the black hole, the faller crosses the horizon. Towards the white hole, its path bends up beside the horizon and never reaches it.*

The player below draws the same picture from two simulated falls. Here each hole is at the right-hand edge, so the
faller moves from left to right:

<iframe src="../../viewer/index.html?player&state=z7VPbbtQwEP2V1fCaTbNhL23eEKISoggEqAhVq5U3mWwMXjuynYSlyr8z4-yFFqoiHnhAREoyczye25m5hRaySQStxM5BdnMLttEs3EAcn7F8VhmFr0V9ElZrJfIvcdkoFX92RkMEDx4tlxHUFktyeQuNlh6yaQSuMt2lMh1kpVAOB-Ct8NUVblAXd-BLiap4hbsjuDUFQgZebpEi5_4DC5m3DZ4cX0mN7kfwubkHfLoWqmFo79VircTufY1I4WEGPUOuUT5kHsoiS7VKk3Q-nqTj5GI1mY2ns3GSxLlr2aiVTq7VKRdvhdxU_hjCC03VeTalzhxRyDS1iyoxytiD4vyOPUEhXEUZUTbUl1O2wlrTXd9VPx5VY9fSv2jR7gK3wVcoozZMLTxJxeK8mFP3nFGygGgfU-oNBV1SMIcKcy85TZoEurb6Stb83wVKN9Y09SHXShYF6jcclN3TcScLXxHTfT9MFqHj9Ok8nSf8xEnE4vnFQeN3MZ2mkwNCLtbUcI7C0wC-wlFJtI6k9mbEGg8cZcRD8FJ7tK1QZEdIaVQYrH1JoY5A6eMURlDIskSLOsdQSB_91jp0lfT463W4f_SPrEMo64FeTv6vw19bB9P4kSn_cCEeJ_HnhaBMBDWiJS6SCGhC0A6jTB8qbjP8XC6UsIPsO-n8HkaxHaTc0B434Spp5WlC94cDPdRFJz2RlsQLpuMbRZ3EMzKRmvN-xjTvLw3IO6IsAH3_HQ" width="100%" height="520" loading="lazy" title="The same fall against each hole's own time, over its lines of flowing space and its light cones"></iframe>

*Distance from the hole across, and time up, each in its own hole's time. Left, the black hole. Right, the white
hole. The thin lines are flowing space, the small cones show which ways light can go from each point, and the dotted
line is the horizon. The faller (blue) is $2.5\,r_s$ from each hole at $t = 0$. Into the black hole it crosses the
horizon after 78 s and reaches the centre after 104 s. Towards the white hole it has only reached $1.29\,r_s$ after
236 s.*
[Open full screen](../../viewer/index.html?state=z7VPbbtQwEP2V1fCaTbNhL23eEKISoggEqAhVq5U3mWwMXjuynYSlyr8z4-yFFqoiHnhAREoyczye25m5hRaySQStxM5BdnMLttEs3EAcn7F8VhmFr0V9ElZrJfIvcdkoFX92RkMEDx4tlxHUFktyeQuNlh6yaQSuMt2lMh1kpVAOB-Ct8NUVblAXd-BLiap4hbsjuDUFQgZebpEi5_4DC5m3DZ4cX0mN7kfwubkHfLoWqmFo79VircTufY1I4WEGPUOuUT5kHsoiS7VKk3Q-nqTj5GI1mY2ns3GSxLlr2aiVTq7VKRdvhdxU_hjCC03VeTalzhxRyDS1iyoxytiD4vyOPUEhXEUZUTbUl1O2wlrTXd9VPx5VY9fSv2jR7gK3wVcoozZMLTxJxeK8mFP3nFGygGgfU-oNBV1SMIcKcy85TZoEurb6Stb83wVKN9Y09SHXShYF6jcclN3TcScLXxHTfT9MFqHj9Ok8nSf8xEnE4vnFQeN3MZ2mkwNCLtbUcI7C0wC-wlFJtI6k9mbEGg8cZcRD8FJ7tK1QZEdIaVQYrH1JoY5A6eMURlDIskSLOsdQSB_91jp0lfT463W4f_SPrEMo64FeTv6vw19bB9P4kSn_cCEeJ_HnhaBMBDWiJS6SCGhC0A6jTB8qbjP8XC6UsIPsO-n8HkaxHaTc0B434Spp5WlC94cDPdRFJz2RlsQLpuMbRZ3EMzKRmvN-xjTvLw3IO6IsAH3_HQ){ target=_blank }

### Light near a white hole

The same flashes as on the [Black Holes](black-holes.md) page, sent by the faller at $3$, $1.5$ and $1.1\,r_s$, each
followed for $0.4\,r_s/c$ (15.8 s):

<iframe src="../../viewer/index.html?player&state=z7dtNi9s4GAfwrzI8e5Vdvzv1rYdlt1DostcQgmPLibYaabDkpCHkuy9yZtKOZJpL8Ux4dIpiW7L9iyD6g54T7KGKCewZPSiolifoB2EaSwjDD6b9YcPr5tvfktOfm-uO12pHVdgNnIf_KSmAwC9Pr1YEnnraKahOoHby8E-td1_olooWqq7mipLx8GfR1Zz_y8RWQaX7gZ4J9FQNXI89x4HNFeskSoogjoOkXCdJkORB_jFs1N5ctGeKbTi99CegdF-z7U5f76NrsaVCm0ul-HEUKjFwTqCRXPYvX5Q-mpGgNS_UwpkAFa26dpL9huk_97Q_jo7j1eODPknDCH8kdbloCyCgJGctkOdRmdhyCqszAUU5bTQzD7Jcmm7r70DGz-OItu3l8PTyNDvWtlR8NTc1w5v-o0i0jqJ7EaGbYpFmM4jEXsQSSbyIJZJ6EUsk8yKWSO5FLJHCFimCKEItUnoRS2ThRSyRj17ktUjsrFnRizhrVtwi8USuQS_i54gt4uQa9CJOrkEv4uQa9CJOrkEv4nONLeJzjS3ic40t4nONJeJzjSPi16yvRBKfa1wRP0dsEZ9rbBGfa2wRn2tsEZ9rbBGfa2wRn2tsEZ9rbBGfaywRn2scEb9mfSWS3lGuWdR50y5mELmbOTKbyN3kmtlE7ibXzCZyN7lmNpG7yTWzidxNrplN5G5yzWwiU7kmRi0ylWtQi0zmGtwiU2tWjCLnS20UVMsgLRdRXERploZJkkVRlJM8jtIkLrIiTcM8yUgQF2WWLYosjtOwLPOySIl7aEVgUzffzI1N8RPoHX3ouDw8MKHlg_m2k5wCAc0e6Wehab-vOVQABDrJuTxc7cZXo2aM23VRBFrWdbSnoqHPv_ZEtddhxzS9VHv9aE5We_3ytFPt9Vdf75k-XqfM7y8AK4P8Xf7RvV0B2HsVebsCMPQiTvBGL-IEb_QiTvBGL-IEb_QiTvBGL-IEb_QiTvBGL-IEb-wibvBGL-LXrDcLwNCL-DlyswAMvYjPNTcLwNCL-FxzswAMvYjPNTcLwNCL-FxzswAMvYhfs94sAEMv4ufIzQIw9CJTueZdbkx4uwIw9CJTuQa3yFSuwS0ylWtwi0zlGtwiU7kGtchkrsEtMrVmxSgy60ZJOegH2f3urZLXtbW7VXJFoG4021OoIgK8PtJ-xN1CdTJ0Tc3r_tLWB6b082FaP15ajRRaDmOfce7IwxcmqLqefGkOlw827oH81PfyoH4-8rwr8jTOjKGHCoLgcTCvRaClQo07LGMCB9bqHVRxmBBQT9S8dnw-n_8H" width="100%" height="480" loading="lazy" title="Flashes of light near a black hole and a white hole"></iframe>

*Left: the black hole's flashes, as on the Black Holes page. Right: the white hole's. The grey rings are space itself,
moving at a speed chosen for the picture: falling into the black hole, and flowing out of the white hole. The faller
(blue) falls through the black hole's horizon, but only creeps in towards the white hole's. Each of the white hole's
flashes is carried outward by the flow (grey arrows), while $g$ (dark arrows) points back in. Close to the horizon,
even the ray sent straight in barely moves.*
[Open full screen](../../viewer/index.html?state=z7dtNi9s4GAfwrzI8e5Vdvzv1rYdlt1DostcQgmPLibYaabDkpCHkuy9yZtKOZJpL8Ux4dIpiW7L9iyD6g54T7KGKCewZPSiolifoB2EaSwjDD6b9YcPr5tvfktOfm-uO12pHVdgNnIf_KSmAwC9Pr1YEnnraKahOoHby8E-td1_olooWqq7mipLx8GfR1Zz_y8RWQaX7gZ4J9FQNXI89x4HNFeskSoogjoOkXCdJkORB_jFs1N5ctGeKbTi99CegdF-z7U5f76NrsaVCm0ul-HEUKjFwTqCRXPYvX5Q-mpGgNS_UwpkAFa26dpL9huk_97Q_jo7j1eODPknDCH8kdbloCyCgJGctkOdRmdhyCqszAUU5bTQzD7Jcmm7r70DGz-OItu3l8PTyNDvWtlR8NTc1w5v-o0i0jqJ7EaGbYpFmM4jEXsQSSbyIJZJ6EUsk8yKWSO5FLJHCFimCKEItUnoRS2ThRSyRj17ktUjsrFnRizhrVtwi8USuQS_i54gt4uQa9CJOrkEv4uQa9CJOrkEv4nONLeJzjS3ic40t4nONJeJzjSPi16yvRBKfa1wRP0dsEZ9rbBGfa2wRn2tsEZ9rbBGfa2wRn2tsEZ9rbBGfaywRn2scEb9mfSWS3lGuWdR50y5mELmbOTKbyN3kmtlE7ibXzCZyN7lmNpG7yTWzidxNrplN5G5yzWwiU7kmRi0ylWtQi0zmGtwiU2tWjCLnS20UVMsgLRdRXERploZJkkVRlJM8jtIkLrIiTcM8yUgQF2WWLYosjtOwLPOySIl7aEVgUzffzI1N8RPoHX3ouDw8MKHlg_m2k5wCAc0e6Wehab-vOVQABDrJuTxc7cZXo2aM23VRBFrWdbSnoqHPv_ZEtddhxzS9VHv9aE5We_3ytFPt9Vdf75k-XqfM7y8AK4P8Xf7RvV0B2HsVebsCMPQiTvBGL-IEb_QiTvBGL-IEb_QiTvBGL-IEb_QiTvBGL-IEb-wibvBGL-LXrDcLwNCL-DlyswAMvYjPNTcLwNCL-FxzswAMvYjPNTcLwNCL-FxzswAMvYhfs94sAEMv4ufIzQIw9CJTueZdbkx4uwIw9CJTuQa3yFSuwS0ylWtwi0zlGtwiU7kGtchkrsEtMrVmxSgy60ZJOegH2f3urZLXtbW7VXJFoG4021OoIgK8PtJ-xN1CdTJ0Tc3r_tLWB6b082FaP15ajRRaDmOfce7IwxcmqLqefGkOlw827oH81PfyoH4-8rwr8jTOjKGHCoLgcTCvRaClQo07LGMCB9bqHVRxmBBQT9S8dnw-n_8H){ target=_blank }

| Flash from ($r_s$) | Space flowing out at | Rays ending further out than they started |
| --- | --- | --- |
| 3 | $0.577c$ | 9 of 12 |
| 1.5 | $0.816c$ | 9 of 12 |
| 1.1 | $0.953c$ | 11 of 12 |

## Just like a black hole

Here is the surprising part. To the faller, and to an observer far away, a fall into a white hole looks *exactly* the
same as a fall into a black hole.

The simulation repeats the [Black Holes](black-holes.md) fall with the flow reversed. The traveller passes the observer
at $20\,r_s$ at $t = 0$, falling in from rest far away, and sends a light signal straight back out every 4 minutes of
its own time, and a few more near the horizon. Black hole on the left, white hole on the right:

<iframe src="../../viewer/index.html?player&state=z7ZjPb9owFMf_FeQddkmo8ztw62HTJk3atF0mVRUyyQO8ujaznTBU8b_vOaG0C-04VRWqL-H52e_5m4-RYn3vSEumUUBaDhtDpld3RDfSBVdkPL5w8cVcsOrmkxLwOJwtmBDjRYOPX0ZJEpDn566vA7LWsMC2dwR-N0xcmjVUlkxxoYGAmJXafBRq80_iG7OrL7AEWR_SGlrQBn6SqdUN7FzCNMJ2fd2es5jGeRhFYVzM4jiMszArxpVp3XzLDZ8L6EtxB6sZX64eNFgmcS_rlqLkQ5ZMJb5HQCollL4fGLt1nUjNzApqgkJQpTkUKT3n9gNK3XZou9WdxrUysz-jixF2vSLvYlaUdY7kjBK8JsG-N5dLbH6NTQ0IpMSdHDyOrpg4SY7nUqtmfa9nxesa5Fe3rTs6V-twaLaNzgsJzPMySV8WSeyRDJEkHskQSeqRDJFkHskQSe6RDJEUHskQSemRDJFMPJKjqxr1TI6Y-PvrMZOnLrDlG2eSeCZHTJ66wk7eOJPsvJiULKvq8oWZ5J7Jnsmu98EwDqNyQmlJ4zih4zSIsyzKaZnQKHLDMInpmNIoSdO0SPIg7cZRGWU0mSQ57jNn1Y3by5lX5EcnCOpRb1e9NyOQLddK3jpyKI3fwmdpQbdM4HLMLJTo7LD9u-3rce6_LldAar5YgAZZwf6Qn7DzNituobfzHsJjO-_5uVez84ownXg774yQvIqd55EkHslJO88jyTySk3aeR1J4JCftPI9k4pGctvOKMKPezvNMTtl5nkmUeCan7bw3y-Q8bZrDJ_HYpkElDFG0SJ0GRLAt6I7oEh-OVMUE031sN9zYfRrYbR9VSlrVdDXuD4OavnAJ5jB5Hzb9D5dO36XWamMeZ77j4XSJ3e4v" width="100%" height="480" loading="lazy" title="Falling into a black hole and into a white hole"></iframe>

*Distance from the hole across, with each hole at the right, and time up, each in its own hole's time. Blue: the traveller. Orange: its signals, back
out to the observer at $20\,r_s$. Purple (black hole only): signals from inside the horizon. Into the black hole the
traveller crosses the horizon; into the white hole it never does, but its signals arrive at the same times. The two
play on one clock, so pressing Play shows the signals reaching the observer together.*
[Open full screen](../../viewer/index.html?state=z7ZjPb9owFMf_FeQddkmo8ztw62HTJk3atF0mVRUyyQO8ujaznTBU8b_vOaG0C-04VRWqL-H52e_5m4-RYn3vSEumUUBaDhtDpld3RDfSBVdkPL5w8cVcsOrmkxLwOJwtmBDjRYOPX0ZJEpDn566vA7LWsMC2dwR-N0xcmjVUlkxxoYGAmJXafBRq80_iG7OrL7AEWR_SGlrQBn6SqdUN7FzCNMJ2fd2es5jGeRhFYVzM4jiMszArxpVp3XzLDZ8L6EtxB6sZX64eNFgmcS_rlqLkQ5ZMJb5HQCollL4fGLt1nUjNzApqgkJQpTkUKT3n9gNK3XZou9WdxrUysz-jixF2vSLvYlaUdY7kjBK8JsG-N5dLbH6NTQ0IpMSdHDyOrpg4SY7nUqtmfa9nxesa5Fe3rTs6V-twaLaNzgsJzPMySV8WSeyRDJEkHskQSeqRDJFkHskQSe6RDJEUHskQSemRDJFMPJKjqxr1TI6Y-PvrMZOnLrDlG2eSeCZHTJ66wk7eOJPsvJiULKvq8oWZ5J7Jnsmu98EwDqNyQmlJ4zih4zSIsyzKaZnQKHLDMInpmNIoSdO0SPIg7cZRGWU0mSQ57jNn1Y3by5lX5EcnCOpRb1e9NyOQLddK3jpyKI3fwmdpQbdM4HLMLJTo7LD9u-3rce6_LldAar5YgAZZwf6Qn7DzNituobfzHsJjO-_5uVez84ownXg774yQvIqd55EkHslJO88jyTySk3aeR1J4JCftPI9k4pGctvOKMKPezvNMTtl5nkmUeCan7bw3y-Q8bZrDJ_HYpkElDFG0SJ0GRLAt6I7oEh-OVMUE031sN9zYfRrYbR9VSlrVdDXuD4OavnAJ5jB5Hzb9D5dO36XWamMeZ77j4XSJ3e4v){ target=_blank }

| Signal sent (traveller's clock, s) | From ($r_s$) | Sent, black hole's time (s) | Sent, white hole's time (s) | Arrives at $20\,r_s$, black hole (s) | Arrives, white hole (s) |
| --- | --- | --- | --- | --- | --- |
| 240 | 18.61 | 240 | 266.2 | 310.72 | 310.72 |
| 960 | 14.09 | 960 | 1080.4 | 1267.68 | 1267.68 |
| 1680 | 8.66 | 1680 | 1940.9 | 2293.06 | 2293.06 |
| 2160 | 3.73 | 2160 | 2614.7 | 3104.66 | 3104.66 |
| 2275.3 | 2 | 2275.3 | 2860.3 | 3393.11 | 3393.11 |
| 2315.1 | 1.2 | 2315.1 | 3054.9 | 3605.20 | 3605.20 |
| 2322.9 | 1.01 | 2322.9 | 3306.1 | 3860.29 | 3860.28 |

*(Both simulations agree with exact general relativity to within 0.02 s.)*

- **For the traveller**, nothing is different. Its clock reads the same at each distance in both. Into the black hole
  it crosses the horizon at **2323.3 s**; into the white hole, by $t = 4000$ s of the white hole's time it is
  $2\times10^{-6}\,r_s$ from the horizon, its clock reads **2323.3 s**, and it is running at less than a millionth of
  the white hole's time.
- **For the observer**, nothing is different either. Each signal arrives at the same time, to a hundredth of a
  second: further and further apart, until they fade away.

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
