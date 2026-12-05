#!/usr/bin/env python3
"""A/B/C trial report. Only reported cloud-token values count as measured."""
import argparse
import json
from pathlib import Path

CASES = ("K1", "K2", "K3")
MODES = ("A", "B", "C")

def load_results(directory):
    out = {}
    for path in sorted(Path(directory).glob("K[123]-[ABC].json")):
        row = json.loads(path.read_text(encoding="utf-8"))
        case, mode = row.get("case_id"), row.get("workflow")
        if case not in CASES or mode not in MODES or path.stem != f"{case}-{mode}":
            raise ValueError(f"Invalid case/arm: {path}")
        if row.get("outcome") not in ("succeeded", "failed", "blocked"):
            raise ValueError(f"Invalid outcome: {path}")
        for field in ("elapsed_seconds", "passed_tests", "total_tests", "cloud_turns",
                      "manual_interventions", "llm_polling_wakeups"):
            if type(row.get(field)) not in (int, float) or row[field] < 0:
                raise ValueError(f"Invalid {field}: {path}")
        if row["passed_tests"] > row["total_tests"]:
            raise ValueError(f"Passed > total tests: {path}")
        if row["outcome"] == "succeeded" and row["passed_tests"] != row["total_tests"]:
            raise ValueError(f"Unverified succeeded outcome: {path}")
        source = row.get("cloud_tokens_source")
        incoming, outgoing = row.get("cloud_input_tokens"), row.get("cloud_output_tokens")
        if source == "unavailable":
            if incoming is not None or outgoing is not None:
                raise ValueError(f"UNKNOWN token counts must be null: {path}")
        elif source in ("provider", "cli"):
            if type(incoming) is not int or type(outgoing) is not int or min(incoming, outgoing) < 0:
                raise ValueError(f"Invalid cloud token telemetry: {path}")
        else:
            raise ValueError(f"Invalid token source: {path}")
        if mode in ("A", "B") and (row.get("granite_input_tokens", 0) or row.get("granite_output_tokens", 0)):
            raise ValueError(f"Granite unexpectedly used in {mode}: {path}")
        out[(case, mode)] = row
    return out

def format_report(rows):
    lines = ["# LAB-ABC-001 — measured results", "",
             "| Case | Workflow | Outcome | Tests | Time (s) | Cloud tokens | Granite tokens | Cloud turns | Manual interventions | LLM polling |",
             "|---|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for case in CASES:
        for mode in MODES:
            r = rows.get((case, mode))
            if r is None:
                lines.append(f"| {case} | {mode} | NOT RUN | — | — | — | — | — | — | — |")
                continue
            cloud = "UNKNOWN" if r["cloud_tokens_source"] == "unavailable" else r["cloud_input_tokens"] + r["cloud_output_tokens"]
            local = r.get("granite_input_tokens", 0) + r.get("granite_output_tokens", 0)
            lines.append(f"| {case} | {mode} | {r['outcome']} | {r['passed_tests']}/{r['total_tests']} | "
                         f"{r['elapsed_seconds']:.1f} | {cloud} | {local} | {r['cloud_turns']} | "
                         f"{r['manual_interventions']} | {r['llm_polling_wakeups']} |")
    lines.extend(["", "## Cloud token comparisons", ""])
    for left_mode, mode in (("A", "B"), ("A", "C"), ("B", "C")):
        pairs = []
        for case in CASES:
            a, b = rows.get((case, left_mode)), rows.get((case, mode))
            if a is not None and b is not None and a["outcome"] == b["outcome"] == "succeeded" and a["cloud_tokens_source"] != "unavailable" and b["cloud_tokens_source"] != "unavailable":
                pairs.append((a["cloud_input_tokens"] + a["cloud_output_tokens"],
                              b["cloud_input_tokens"] + b["cloud_output_tokens"],
                              a["elapsed_seconds"], b["elapsed_seconds"]))
        if not pairs:
            lines.append(f"- {left_mode} vs {mode}: **UNKNOWN**; no paired successful tasks with measured cloud tokens.")
            continue
        base = sum(x[0] for x in pairs)
        other = sum(x[1] for x in pairs)
        delta = base - other
        fraction = 100.0 * delta / base if base else 0.0
        ta = sum(x[2] for x in pairs) / len(pairs)
        tb = sum(x[3] for x in pairs) / len(pairs)
        lines.append(f"- {left_mode} vs {mode}: {delta:+,} cloud tokens ({fraction:+.1f}%) over {len(pairs)}/3 measured pairs; mean latency {ta:.1f}s vs {tb:.1f}s.")
    lines.extend(["", "UNKNOWN is not zero. Cloud tokens include all supervisor/worker/retry usage if and only if telemetry is available.",
                  "Small fixture results are preliminary and do not establish production-level savings.", ""])
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", default="results")
    parser.add_argument("--out")
    args = parser.parse_args()
    try:
        report = format_report(load_results(args.results))
        if args.out:
            Path(args.out).write_text(report, encoding="utf-8")
            print(args.out)
        else:
            print(report)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print("BENCHMARK_INVALID:", exc)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
