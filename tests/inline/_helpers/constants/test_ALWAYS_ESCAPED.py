import pytest
from simplibs.markdown.inline._helpers import ALWAYS_ESCAPED, LINE_START_ESCAPED


def test_always_escaped_is_a_frozenset() -> None:
    assert isinstance(ALWAYS_ESCAPED, frozenset)


def test_always_escaped_content() -> None:
    assert ALWAYS_ESCAPED == frozenset({"\\", "`", "*", "_", "[", "]", "<", ">", "&", "~", "$"})


@pytest.mark.parametrize("char", sorted(ALWAYS_ESCAPED))
def test_always_escaped_items_are_single_characters(char) -> None:
    assert len(char) == 1


def test_always_escaped_does_not_overlap_line_start_escaped() -> None:
    assert ALWAYS_ESCAPED.isdisjoint(LINE_START_ESCAPED)
