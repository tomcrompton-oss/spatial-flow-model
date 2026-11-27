# Rules for every review subagent

You are one of several independent reviewers of this repository (/Users/tom/code), each covering one area of
`notes/review-brief.md`. Read that brief in full first; it defines the project, the scope, the rules, your area's
checklist and the findings format. Then read `docs/appendix-a/simulator.md`, `docs/appendix-a/models.md` and
`docs/conclusion/step-by-step.md` to get the shape of the model and code.

Hard rules (from the brief):
- Do NOT edit anything in docs/, engine/, studies/, scripts/, web/, tests/ or mkdocs.yml. Write only inside
  notes/review/ (your report) and notes/review/scratch/<your-area>/ (scratch scripts).
- Every study run needs a hard limit: `perl -e 'alarm 900; exec @ARGV' python3 studies/<study>.py`. No `timeout`
  command exists. Kill anything that hangs. Other reviewers are running studies too, so keep reruns to the ones
  that matter and prefer short ones. Never run scripts/publish_run.py.
- Install nothing. numpy and sympy are available. Build the site only with `.claude/venv/bin/mkdocs build` and only
  if your area needs it (build into a scratch dir: `-d notes/review/scratch/<your-area>/site`).
- Web searches are for references and prior work only; send nothing from the repo except search terms.
- No git commits, no branch changes.
- Skip the unwritten pages (docs/index.md, docs/preface.md, docs/conclusion/index.md, docs/appendix-b/index.md) and
  the out-of-scope folders (archive/, logs/ as subject matter, notes/drafts/, viewer/).

Reporting:
- Write your report file EARLY and append to it as you go, so a stopped session still leaves results.
- Each finding: where (file:line), what is wrong (quote a few words), why it matters, the fix (specific enough to
  apply), severity (critical / major / minor), and your confidence where you are unsure. "I couldn't verify this"
  is a useful finding. Don't guess; don't pad. Say plainly what you checked by rerunning and what only by reading.
- Start the report with a short "Top findings" list (most severe first) and a line on what you did not get to.
- Your final message back should be a brief summary: the report path, the top five findings, and anything unverified.
