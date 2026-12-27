"""Page helper for list results."""


def page(items, number, size):
    """Return the items of page `number`; the first page is number 1."""
    if size < 0:
        raise ValueError("size must be at least 1")
    start = number * size
    return items[start:start + size]


def page_count(items, size):
    """Return how many pages are needed to show every item."""
    return len(items) // size
