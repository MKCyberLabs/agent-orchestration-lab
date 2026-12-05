# LAB-HERDR-001 — Fix CBDS outcome counting via supervised Herdr worker

**Environment:** sandbox demonstration only. **Base branch:** `experiment/herdr-granite-worker-20261205`. **Do not merge into main automatically.**

## Intentional defect
`outcome_counter.count_outcomes()` silently ignores mixed-case, padded and unknown CBDS outcomes.
Our contract recognizes exactly `succeeded`, `failed` and `blocked`.

## Acceptance criteria
1. Normalize string outcomes with `.strip().lower()` before counting.
2. Reject unknown outcomes and non-string values using `ValueError` rather than ignoring them.
3. Preserve the return shape: a dictionary with all three canonical keys and integer counts.
4. Make all five supplied tests pass without changing the tests.
5. One worker fixes code on an isolated worker branch/worktree, and reports completion through CBDS.
6. Supervisor AGY-Rohit independently verifies the diff/test evidence, then reports back to owner.

## Initial verification
```bash
python3 -m unittest discover -s experiments/herdr_granite_worker_demo -p 'test_*.py' -v
```
Baseline intentionally has **one passing test and four failing tests**.

## Roles and handoff
- **AGY-Rohit Supervisor (Hydrogen Medium):** use existing Herdr tab, assign work, validate evidence and guard merges.
- **AGY-Rohit Worker (separate AGY process/pane):** implement only `outcome_counter.py` on a dedicated branch/worktree; run all tests; send `cbds done` within an actual dispatch context.
- **Granite 4.2 3B:** read a bounded sanitized test-failure summary via the existing Python/Ollama API pane; return suggestion JSON only. No code execution, Git writes or authority to mark success.
- **Owner:** approves any integration.

No changes to production repositories, secrets, Git history or existing agent panes.
