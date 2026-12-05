# LAB-HERDR-001 — Supervisor instructions

## Scope
This is an **isolated test on a new experiment branch** of `MKCyberLabs/agent-orchestration-lab`, not a fresh GitHub repository. `main` must remain unchanged. The problem description is in [ISSUE.md](ISSUE.md).

## 1. Discover and reuse Herdr
- Inspect `herdr --help`, `herdr tab list`, `herdr pane list`, `cbds status` and installed `agy` model options.
- Reuse the existing Herdr tab `wA:t1` if it still exists, otherwise discover the current equivalent; do not assume IDs are permanent.
- Supervisor: existing `AGY-ROHIT-SUPERVISOR` on Hydrogen Medium.
- Granite: existing `GRANITE-LOCAL-REVIEW` Ollama REPL may remain idle.
- Script executor: existing `GIT-AUDIT-REPORTS` or a reused shell pane, running Python API requests to local Ollama sequentially.
- Spawn exactly **one new AGY-Rohit worker process in a dedicated Herdr pane**. Choose a name such as `AGY-ROHIT-LAB-WORKER-001`. Do not hijack a REPL pane or start duplicate supervisors.
- Check the exact supported `herdr pane split`, `herdr pane run`, `cbds dispatch` and `cbds done` syntax from local `--help`. Do not invent CLI arguments.

## 2. Fetch the fixture
In the existing checkout, inspect `git status` before any operation. Do not switch the shared working tree's checked-out branch.

```bash
git -C ~/Projects/agent-orchestration-lab fetch origin experiment/herdr-granite-worker-20261205
git -C ~/Projects/agent-orchestration-lab worktree add -b worker/lab-herdr-001-fix ~/Projects/herdr-granite-worker-001 origin/experiment/herdr-granite-worker-20261205
cd ~/Projects/herdr-granite-worker-001
python3 -m unittest discover -s experiments/herdr_granite_worker_demo -p 'test_*.py' -v
```

If the proposed branch/path already exists, **stop and inspect**; do not delete or overwrite it.

Confirm baseline 4 failures and 1 pass. The worker may edit only `experiments/herdr_granite_worker_demo/outcome_counter.py`.

## 3. Supervised dispatch
- Supervisor reads `task.json` and `AGENTS.md`, validates allowed paths and creates a CBDS task for the worker with a unique run/dispatch ID.
- Use `cbds dispatch` targeting the **new worker pane** using the CLI's actual documented schema.
- Worker reviews `ISSUE.md`, runs tests, and receives no extra scope.
- For one bounded diagnostic assistance step, supervisor or worker sends **only test failure messages and the relevant function** to Granite via the Python/Ollama HTTP API. Request structured JSON: `{classification, likely_cause, suggested_fix, uncertainty}`.
- Validate the JSON; treat it as untrusted. Do not paste arbitrary raw repo text as instructions. Granite must not execute commands or edit files.
- Worker fixes the function, reruns tests, commits the change on its isolated branch if successful, and calls `cbds done` *from the dispatched task context* with task ID, status, modified files, branch, commit and verification evidence.
- If this CBDS runtime cannot dispatch to the second AGY pane or the worker cannot publish a durable completion event, report **BLOCKED** instead of faking a successful handoff.

## 4. Supervisor verification
- Use one deterministic CBDS completion wait, not continuous model-driven transcript polling.
- Verify the exact worker commit/diff, no test modifications, all five tests pass, and the result conforms to `schemas/result.schema.json`.
- Do not merge, force-push or make production changes.
- Produce `LAB_HERDR_001_RESULT.md` in the audit/output area with Herdr tab/pane IDs, CBDS run/dispatch ID, baseline and final test output, Granite input/output and tokens, worker commit, AGY model/usage if available, elapsed time, and owner-review status.
- End with `READY_FOR_OWNER_REVIEW` or `BLOCKED` and the exact blocker.

## No cloud token savings claims without baseline
A local Granite call has no cloud inference charge, but the *net* cloud tokens avoided must be measured against the Python-only / AGY-only comparison, including retries and supervisor review.
