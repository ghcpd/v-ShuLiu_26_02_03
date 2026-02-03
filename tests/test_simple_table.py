from src.simple_table import render_row


def test_render_row_happy_path():
    headers = ["name", "age"]
    row = ["Alice", 30]
    result = render_row(headers, row)
    assert result == "name=Alice | age=30"


def test_render_row_mismatched_lengths_raises():
    headers = ["name"]
    row = ["Alice", 30]
    try:
        render_row(headers, row)
    except ValueError as exc:
        assert "same length" in str(exc)
    else:  # pragma: no cover - defensive safety
        raise AssertionError("Expected ValueError to be raised")
