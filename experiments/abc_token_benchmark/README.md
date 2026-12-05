# LAB-ABC-001 — AGY / Herdr / CBDS / Granite Benchmark

**Isolated fixture for comparing cloud usage and quality on small bug fixes.** Do not merge, delete, alter other repositories or reuse past solutions.

| Arm | Definition |
|---|---|
| **A** | ONE AGY-Rohit (Gemini 4 Hydrogen Medium), direct fix; no extra worker; NO Granite |
| **B** | ONE AGY-Rohit supervisor + ONE AGY-Rohit worker (both Medium), Herdr + CBDS; NO Granite |
| **C** | Same as B, with exactly ONE bounded local Granite 4.2 3B diagnostic request via the existing serialized Ollama queue |

The three cases are deliberately broken:
- K1: `cases/K1_status/status_map.py` — normalization, aliases, validation (5 tests)
- K2: `cases/K2_page/pagination.py` — page bounds and argument validation (5 tests)
- K3: `cases/K3_latest/task_summary.py` — latest outcome per unique task and validation (6 tests)

Run tests from the repository root with
```bash
python3 -m unittest discover -s experiments/abc_token_benchmark/cases/K1_status -p 'test_*.py' -v
python3 -m unittest discover -s experiments/abc_token_benchmark/cases/K2_page -p 'test_*.py' -v
python3 -m unittest discover -s experiments/abc_token_benchmark/cases/K3_latest -p 'test_*.py' -v
```

**Do not run the cases on main.** Prepare nine fresh local worktrees from the *same* immutable experiment base commit, never from another arm's commit. Each trial may change only its assigned case implementation file. Tests must remain unchanged.

Balanced trial order:
`K1-A, K1-B, K1-C, K2-B, K2-C, K2-A, K3-C, K3-A, K3-B`

For fair comparisons, use fresh AGY conversational context for every trial, use the exact same user task acceptance for all three arms, record retries rather than hiding them, and keep previous arm results inaccessible to subsequent agents.

Capture actual cloud input/output token usage **across supervisor plus worker**, from provider/CLI instrumentation if available. If unavailable use `null`, never zero or a guessed estimate. Measure time, correctness, manual interventions, AI polling, model calls and C-only Granite tokens/latency.

Read [RUNBOOK.md](RUNBOOK.md), [MASTER_PROMPT.md](MASTER_PROMPT.md) and [TRIAL_TEMPLATE.json](TRIAL_TEMPLATE.json). Save reports under `~/audits/abc-benchmark-20261205/` outside all benchmark worktrees.
