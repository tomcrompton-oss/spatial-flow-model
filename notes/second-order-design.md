# The second order beyond Newton: a design note

December 2026. This is a working note, not a website page. It plans the first test at which the model could
disagree with general relativity. It follows `notes/trace-free-field-design.md`, whose eight experiments carried the
waves to the first order beyond Newton and found the model in agreement there. That agreement was guaranteed: at that
order the waves need only the near zone's space and the bodies' motion to the first order, and the model's are general
relativity's.

## Where the model could part from general relativity

The model's space is taken from general relativity's metric, to the first order beyond Newton, written in the
model's slicing. In that slicing, clocks keep free-fall time. Part 2's "space stretched across the flow" is that space.
Intrinsically it is conformally flat. The stretch along $\mathbf u\mathbf u$ comes from the slicing, not from a
trace-free part that a change of spatial coordinates could not remove. Put another way, its Cotton–York tensor
vanishes at that order.

At the second order this stops being true in general relativity. In harmonic coordinates the spatial metric at
$O(c^{-4})$ contains the potential $\hat W_{ij}$, sourced by the bodies' stress and by the field's own stress
$\partial_iU\,\partial_jU$. Its trace-free part is not a gradient. The approximation that keeps space conformally flat,
Isenberg, Wilson and Mathews' (IWM), is known to agree with general relativity at the first order and to depart from
it at the second. The literature to read and cite before any page says so:
- J. Isenberg's 1978 preprint, published 2008 in *Int. J. Mod. Phys. D* 17, 265;
- Wilson and Mathews 1995;
- R. Rieth's 1997 analysis of the conformally flat condition at the second order;
- Schäfer and Gopakumar, *Phys. Rev. D* 69, 021501 (2004).

These citations are from memory and must be checked before use.

So the question has two halves:
1. **Does general relativity's second-order space, in the model's slicing, have a trace-free part?** That is, does the
   Cotton–York tensor of the spatial metric fail to vanish at $O(c^{-4})$ when the slicing has unit lapse, as it does
   for maximal slicing? The slicing changes the spatial metric at this order, so this has to be checked and not
   assumed.
2. **If it does, does the model supply it?** The model now carries space's trace-free part as a field (step 5.2). That
   field's near zone, its instantaneous part, is sourced by the bodies' stress and the field's stress. In general
   relativity those are $\hat W_{ij}$'s sources. If the carried field's near zone is fed back into the space the
   bodies move in, the model has the part IWM lacks. If it is not, the model at the second order is an IWM-like
   approximation in another slicing, and should disagree with general relativity by an amount that grows with $\nu$.
   For a test body round a heavy one ($\nu \to 0$) there is no disagreement, since one body's space is flat in the
   model's slicing.

Either answer is worth having. The first would show that the flow plus its carried field is general relativity at the
second order. The second would give a definite, computable difference, of the kind detectors constrain through a
binary's phasing at the second order.

## The steps

**Step A: algebra (sympy).**
- **Write general relativity's second-order near-zone metric for two point masses in the model's slicing.**
  - The harmonic potentials $V$, $V_i$, $\hat W_{ij}$, $\hat R_i$ and $\hat X$ are in Blanchet's review
    (`references.md`), with closed forms for two bodies, including the $\ln(r_1 + r_2 + r_{12})$ function in
    $\hat W_{ij}$.
  - The time is changed to free-fall time, $t \to t + S/c^2 + S_4/c^4$, with $S$ the first-order action. This gives the
    lapse 1, and reads off the shift and the spatial metric to $O(c^{-4})$.
- **Compute the spatial metric's Cotton–York tensor at $O(c^{-4})$**, symbolically or at sample points.
- **The answer is yes or no.** Expected: non-zero, through the cross terms $\partial_iU_1\,\partial_jU_2$, and zero when
  either mass is zero.
- **Cost:** a few days. It needs care with the free-fall time at the second order, where the flow's own
  second-order correction enters.

**Step B: the carried field's near zone against $\hat W_{ij}$.**
- If step A's answer is yes, compare the trace-free part that step A finds with the near zone of the field that
  `engine/wave_field.py` carries.
- That field's source is `wave_field.py`'s bodies and cross stress. Its instantaneous part, the solution of Poisson's
  equation with that source, is a candidate for $\hat W_{ij}$'s trace-free part.
- The check is point by point on the grid, for a circular binary, against step A's closed form.
- **What could go wrong:** the two may differ by a gradient, because of the coordinates. The comparison should be of
  the Cotton–York tensor, or of the transverse-traceless part, not of the raw components.

**Step C: what it does to the orbit.** This is the test that matters.
- **The quantity is gauge-invariant:** the circular orbit's energy against $x$,
  $$E = -\tfrac12\mu c^2x\left[1 - \left(\tfrac34 + \tfrac{\nu}{12}\right)x
  + \left(-\tfrac{27}{8} + \tfrac{19}{8}\nu - \tfrac{\nu^2}{24}\right)x^2\right].$$
- **Compute it three ways:**
  - general relativity's;
  - the model with its second-order space but no trace-free part;
  - the model with the carried field's part fed back.
- **The route:** the model at the second order needs equations of motion it does not have. A body moving with its
  space, averaged as in step 4.1, at the next order, needs the second-order flow too. The cheapest way to the energy
  is the conservative two-body Hamiltonian at the second order with and without the trace-free terms. The IWM
  literature has done the second of these in maximal slicing, and the energy is slicing-independent. So step C can
  start from the literature's IWM energy, checked by our own sympy, before anything is built in the engine.
- **The periastron advance at the second order** is a second gauge-invariant check. Take its coefficient from
  Blanchet's review, and check it, before use.

**Step D: the flux at the second order.** Only after C.
- **GR's circular flux at $x^2$** is $-\tfrac{44711}{9072} + \tfrac{9271}{504}\nu + \tfrac{65}{18}\nu^2$. This
  coefficient is from memory: check it against Blanchet's review.
- **The source:** at this order the field's own energy and stress enter the waves' source, as a non-compact source.
  The carried field supplies it if its second-order iteration is done: solve, form the field's stress from the
  carried field, and solve again.
- **What it gives:** the second-order phasing, and the inspiral's orbit count to the order detectors constrain.

## What would count

- **Agreement:** step A yes, step B matching to the grid's accuracy, and step C's third way giving general relativity's
  $x^2$ coefficient. Then the flow, carrying its trace-free part, is general relativity at the second order, and the
  model's claim to be a picture of general relativity extends there.
- **Disagreement:** step C's second way differing from general relativity, with the field not fed back. Then the model
  as Parts 2 to 4 built it, with space taken only from the constraints, is IWM-like at the second order. It would need
  the carried field to be right. That is a statement about the model's construction, and worth a page.
- **A surprise:** step A no. Then the model's slicing makes second-order space conformally flat where maximal slicing
  cannot. That would be new, and would need checking with great care, because it would contradict the usual reading
  of the IWM results.

## Order and cost

Step A first. It is algebra, it decides whether B is needed, and it is cheap compared with anything in the engine.
Then step C from the literature's Hamiltonians, checked by sympy. Steps B and D build on the engine and are the large
pieces. Nothing here changes the website until step C has an answer.
