# Master prompt — Existing AGY-Rohit supervisor

Execute LAB-ABC-001: compare workflow A (one AGY-Rohit Medium), B (AGY-Rohit Medium supervisor + one Medium worker via Herdr/CBDS), and C (same as B with one bounded Granite 4.2 3B local diagnostic call).

Repo: MKCyberLabs/agent-orchestration-lab
Branch: experiment/abc-granite-savings-20261205
Fixture: experiments/abc_token_benchmark/
Read README.md, RUNBOOK.md and TRIAL_TEMPLATE.json.

AUTHORIZED: Fetch benchmark branch; create separate isolated branch and worktree PER trial; run baseline/final tests; edit only the single assigned implementation file; generate audit reports outside the repository; use safe Herdr/CBDS dispatch; use single-slot Granite queue in C; verify independently. NOT AUTHORIZED: modify any production project, change tests, merge, reset, force push, delete, prune, or change default branch.

All nine trials use the exact same initial code for each case. Order K1-A,K1-B,K1-C,K2-B,K2-C,K2-A,K3-C,K3-A,K3-B. Every AGY session starts with a fresh task-only context; never pass one arm's fix/result into another. Every cloud session is Gemini 4 Hydrogen Medium. Verify HOME/agent profile before CBDS dispatch. No LLM-driven polling of terminal or Granite outputs; deterministic wait only.

A: one AGY session fixes the assigned module; tests, commits scoped change, produces report. B: supervisor dispatches actual CBDS task to one AGY worker, receives durable cbds done and independently verifies; no Granite. C: same as B, but request exactly one sanitized JSON diagnosis through granite_queue_runner.py and a deterministic completion wait; Granite advises but does not write code, approve success or execute commands.

Record after each trial JSON under ~/audits/abc-benchmark-20261205/results with elapsed wall time, tests, cloud token input+output for ALL AGY sessions (including retries), telemetry source, total turns, manual interventions, model-driven polling wakeups, local Granite tokens and duration, IDs, commit SHA and exact verification evidence. If cloud usage unavailable, write cloud_tokens_source=unavailable and input/output token counts null, NOT zero. Never claim unmeasured token savings. Run bench_summary.py and produce ABC_REPORT.md with paired A-versus-B and A-versus-C comparisons.

Stop on wrong profile, missing CBDS completion, unauthorized file mutations or failed verification; preserve failure records. Final report should be READY_FOR_OWNER_REVIEW or BLOCKED, and include evidence without merging anything.
