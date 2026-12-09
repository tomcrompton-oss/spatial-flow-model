# Prior-work review: brief for the searchers

The Spatial Flow Model (website built from `docs/`) presents general relativity as space flowing through flat space
(Gullstrand–Painlevé / river-model picture), extended step by step. The pieces, numbered as in
`docs/conclusion/step-by-step.md`:

- 1.1–1.2 One body: space flows in at the escape speed through flat space; motion through it is special relativity
  (Schwarzschild in GP coordinates).
- 1.3 Spinning body: space twists as it flows (Kerr, Doran / Hamilton–Lisle river).
- 2.1 Several bodies at rest: a flow with no curl, u = -grad S with |grad S|^2 = sum 2GM_i/d_i (zero-energy free fall
  from rest at infinity in the combined Newtonian potential), with seams between bodies' regions where the flow jumps.
- 2.2 Curved space: spatial metric gamma = delta + (u^2 delta - u u)/c^2, from the Hamiltonian constraint with unit lapse.
- 2.3 Flow correction at 1PN built along flow lines.
- 3.1 Moving body carries its flow; 3.2 one potential for moving bodies obeying Bernoulli/Hamilton–Jacobi
  u^2/2 - dS/dt = Phi (unit lapse, geodesic/"free-fall" slicing, irrotational shift = -grad S).
- 3.3 1PN corrections in this slicing: the full many-body 1PN metric in unit-lapse, free-fall slicing; corrections
  fixed by the momentum constraint and Raychaudhuri's equation.
- 4.1 Bodies move with their own space averaged over a small sphere (Hadamard finite part) -> exactly the 1PN EIH
  two-body accelerations.
- 4.2 Spinning bodies: spin as a swirl 2G J x x / c^2 r^3 in the flow, flat space, unit lapse (cf. Baines–Berry–Simpson–Visser
  Lense–Thirring in PG form).
- 5.1 Radiation reaction put into the flow through Bernoulli's equation via the Burke–Thorne potential.
- Part 5: a gravitational wave as a (shearing) flow through flat space.
- Part 6: Hawking/Unruh temperature from the flow's gradient at the horizon (analogue gravity).
- Rabbit hole "Two Flows at Once": keeping both bodies' flows at once where free-fall paths cross, as two streams or as
  two wavefunctions added (Schrödinger method from cosmology).
- Seams and folds: free-fall slicing fails where free-fall paths cross.
- Also: a catalogue of rules that fail (flows added as vectors, etc.) tested against lunar ranging, Cassini, binary
  pulsars; and an interactive simulator.

The current Prior Work page is `docs/references/prior-work.md` (read it first: it lists what a previous targeted
search found; do not just repeat it, extend and test it).

## Method

- Search arXiv (export.arxiv.org/api/query), INSPIRE (https://inspirehep.net/api/literature?q=...&size=100&fields=titles,authors.full_name,arxiv_eprints,dois,citation_count —
  use `refersto:arxiv:XXXX` for papers citing XXXX, and `citedby:` / the record's references for backwards),
  Semantic Scholar (api.semanticscholar.org/graph/v1/paper/arXiv:XXXX/citations?fields=title,authors,year,externalIds&limit=1000),
  and web search for NASA ADS, AJP, EJP and other non-arXiv items.
- Follow citations both ways from the key papers. Scan titles of all citing papers; read abstracts of likely ones;
  read relevant sections (arXiv full text) of the closest.
- Never invent a reference. Every entry must have a link you actually retrieved. Mark anything you could not open
  (paywalled, no arXiv version) as "not read".

## Output

Write your findings to the file named in your task, as markdown:

1. A short summary (10–20 lines): the closest papers to the model's pieces in your area, and for each piece in your
   area a verdict: already published / partly published / not found, with one-line reason.
2. A table of every paper considered: authors, year, title, link, how found (keyword / cites X / cited by X), what
   was read (title / abstract / full text / not read), relevance (one line), verdict (irrelevant / background /
   close / same as piece N).
3. What you searched: queries, citation lists followed (with counts), and what you could not access.
