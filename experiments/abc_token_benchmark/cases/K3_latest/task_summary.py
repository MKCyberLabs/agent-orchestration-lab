"""Count each unique task's latest CBDS status."""
VALID = ("succeeded", "failed", "blocked")

def summarize(rows):
    """Return counts for each task's latest valid report.
    Normalize string outcomes. Reject non-dict rows, missing/invalid task IDs and
    invalid outcomes via ValueError.
    """
    counts = {key: 0 for key in VALID}
    # Intentional bug: counts repeated IDs, silently discards invalid rows.
    for row in rows:
        if isinstance(row, dict) and row.get("outcome") in counts:
            counts[row["outcome"]] += 1
    return counts
