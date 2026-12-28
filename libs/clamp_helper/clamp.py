"""Clamp helper for number ranges."""


def clamp(value, low, high):
    """Return `value`, moved to the nearest end when it is outside `low`..`high`."""
    return max(low, min(value, high))
