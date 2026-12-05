"""Simple event list pagination."""

def page(items, offset, limit):
    """Return at most limit items from offset, nonnegative int parameters (not bool).
    Raise ValueError for invalid offset and limit.
    """
    # Intentional bug: off-by-one and no argument validation.
    return items[offset:offset + limit + 1]
