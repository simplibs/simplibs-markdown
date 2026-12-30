import pytest
from simplibs.markdown._common.helpers import prefix_lines


@pytest.mark.parametrize(
    "lines, first, rest, expected",
    [
        # No lines, no result
        ((), "> ", None, ()),
        # `rest` defaults to `first`
        (("a", "b"), "> ", None, ("> a", "> b")),
        (("a",), "> ", None, ("> a",)),
        # The first line carries the marker, the others are indented
        (("a", "b", "c"), "- ", "  ", ("- a", "  b", "  c")),
        # A footnote: marker first, four spaces after
        (("a", "b"), "[^1]: ", "    ", ("[^1]: a", "    b")),
        # An empty line keeps the prefix but loses the spaces behind it
        (("a", "", "b"), "> ", None, ("> a", ">", "> b")),
        # A prefix of spaces only becomes a truly empty line
        (("a", "", "b"), "- ", "  ", ("- a", "", "  b")),
        # An empty FIRST line uses the stripped first prefix
        (("", "x"), "- ", "  ", ("-", "  x")),
        # An explicit empty `rest` is not the same as None
        (("a", "b"), "> ", "", ("> a", "b")),
        # Leading spaces of a line are kept
        (("  a",), "> ", None, (">   a",)),
    ],
)
def test_verify_the_first_line_gets_first_the_others_rest_and_empty_lines_are_not_padded(lines, first, rest, expected) -> None:
    assert prefix_lines(lines, first, rest) == expected


def test_prefix_lines_returns_a_tuple() -> None:
    assert isinstance(prefix_lines(["a", "b"], "> "), tuple)


def test_prefix_lines_accepts_a_generator() -> None:
    assert prefix_lines((line for line in ("a", "b")), "- ", "  ") == ("- a", "  b")


def test_prefix_lines_does_not_change_its_input() -> None:
    lines = ["a", "", "b"]
    prefix_lines(lines, "> ")
    assert lines == ["a", "", "b"]


def test_prefix_lines_nests_from_the_inside_out() -> None:
    inner = prefix_lines(("a", "b"), "> ")
    outer = prefix_lines(inner, "- ", "  ")
    assert outer == ("- > a", "  > b")
