def render_row(headers, row):
    """Render a single row as a simple pipe-separated string.

    This is a tiny stand-in for a more complex table formatting library.
    It is only here to provide some "business" logic for tests.
    """
    if len(headers) != len(row):
        raise ValueError("headers and row must have the same length")
    cells = []
    for header, value in zip(headers, row):
        cells.append(f"{header}={value}")
    return " | ".join(cells)
