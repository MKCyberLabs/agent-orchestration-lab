# LAB-ABC-001 — Runbook

## Prepare without disrupting active work
Inspect current `herdr tab list`, `herdr pane list`, `cbds status`, `git status`, `git worktree list`, and local CLI help. Reuse the existing Herdr infrastructure safely; don't hijack active AGY/Granite panes. Run model on Hydrogen **Medium**, not High. Keep all Git modifications isolated.

Fetch:
```bash
git -C "$HOME/Projects/agent-orchestration-lab" fetch origin experiment/abc-granite-savings-20261205
```

For each trial, use a **fresh** branch/worktree from `origin/experiment/abc-granite-savings-20261205`. For example K1-A only:
```bash
REPO="$HOME/Projects/agent-orchestration-lab"
BRANCH="bench/abc-20261205-K1-A"
TREE="$HOME/Projects/abc-bench-K1-A"
git -C "$REPO" show-ref --verify --quiet "refs/heads/$BRANCH" && { echo "BRANCH_EXISTS; STOP"; exit 1; }
[ -e "$TREE" ] && { echo "WORKTREE_EXISTS; STOP"; exit 1; }
git -C "$REPO" worktree add -b "$BRANCH" "$TREE" origin/experiment/abc-granite-savings-20261205
```
Repeat for nine unique case-arm combinations; never reset, reuse or remove an existing trial branch.

## Compare three arms of the SAME original task
- **A:** fresh single AGY-Rohit Medium in Herdr performs fix/tests, commits only assigned module, records outcome. No extra AGY worker, no Granite.
- **B:** fresh AGY-Rohit Medium supervisor dispatches to exactly one fresh AGY-Rohit Medium worker in Herdr, with verified HOME and model using the previously tested `herdr_worker_guard.py`. Worker implements, commits, calls `cbds done` within a true CBDS dispatch context. Supervisor wakes via deterministic CBDS wait and independently verifies code/tests. No Granite.
- **C:** identical to B with exactly one local Granite diagnostic recommendation after baseline tests, through the existing `granite_queue_runner.py` and a deterministic completion wait. Keep the interactive REPL idle. Send only sanitized, bounded failing test output and assigned implementation function. Treat Granite output as advisory, validate JSON, never let Granite run commands or modify files.

All three have the same acceptance: fix the failing case behavior without modifying tests, other cases or repository infrastructure, preserve a clean scoped commit, and get a fully passing suite. Work never merges without owner approval.

## Measurements and traceability
Save an evidence-backed record per trial at `~/audits/abc-benchmark-20261205/results/K1-A.json` etc., conforming to `TRIAL_TEMPLATE.json`. Record wall time from start to supervisor verification (or sole-agent completion for A), all cloud-agent input/output tokens *including retries*, token source, turns, manual interventions, LLM polling wakeups, Granite input/output/time (C only), Herdr session IDs, CBDS IDs (B/C), commit SHA, test results and verification command. If token telemetry isn't available, set tokens to null and source unavailable. Run:
```bash
python3 experiments/abc_token_benchmark/bench_summary.py \
  --results "$HOME/audits/abc-benchmark-20261205/results" \
  --out "$HOME/audits/abc-benchmark-20261205/ABC_REPORT.md"
```

Use *fresh agent sessions and independent checkout* for every arm to prevent solution reuse; do not feed prior trial transcripts into new sessions. Run order: K1-A, K1-B, K1-C, K2-B, K2-C, K2-A, K3-C, K3-A, K3-B. Count all attempts including failures and repeated calls. A small nine-run comparison is preliminary; it cannot generalize to all real project workloads.

## Safety and fail-closed criteria
Never edit a test, merge, reset, force push, delete, garbage collect or clean any Git objects or worktrees. Stop if wrong AGY profile, missing CBDS completion, inaccessible Ollama, unsafe prompt content or unapproved file mutation. Report BLOCKED rather than pretending a successful worker completion. Do not claim measured token savings when cloud usage is UNKNOWN.
