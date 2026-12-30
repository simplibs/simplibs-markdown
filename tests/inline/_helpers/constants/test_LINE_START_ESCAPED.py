import pytest
from simplibs.markdown.inline._helpers import LINE_START_ESCAPED


def test_line_start_escaped_is_a_frozenset() -> None:
    assert isinstance(LINE_START_ESCAPED, frozenset)


def test_line_start_escaped_content() -> None:
    assert LINE_START_ESCAPED == frozenset({"#", "+", "-", "="})


@pytest.mark.parametrize("char", sorted(LINE_START_ESCAPED))
def test_line_start_escaped_items_are_single_characters(char) -> None:
    assert len(char) == 1
