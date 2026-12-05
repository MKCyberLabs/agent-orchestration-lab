"""Normalize task statuses to canonical CBDS values."""
CANONICAL = ("succeeded", "failed", "blocked")
ALIASES = {"ok": "succeeded", "error": "failed", "waiting": "blocked"}

def canonical_status(value):
    """Return canonical status or raise ValueError on unsupported input."""
    if not isinstance(value, str):
        raise ValueError("status must be a string")
    # Intentional bug: no whitespace handling, aliases or unknown-status rejection.
    return value.lower()
