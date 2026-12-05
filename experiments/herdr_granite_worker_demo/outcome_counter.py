"""Tiny CBDS outcome counter used only for a supervised worker experiment."""

ALLOWED = ("succeeded", "failed", "blocked")


def count_outcomes(values):
    """Count CBDS outcomes; input may contain leading/trailing spaces or mixed case."""
    counts = {key: 0 for key in ALLOWED}
    for value in values:
        # Intentional bug: ignores unexpected, padded and mixed-case values.
        if value in counts:
            counts[value] += 1
    return counts
