import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.markdown.base_class.enums import NodeLevel
from simplibs.markdown.inline.Emphasis import Emphasis
from simplibs.markdown.inline.InlineCode import InlineCode
from simplibs.markdown.inline.InlineJoin import InlineJoin
from simplibs.markdown.inline.enums import EmphasisKind, EmphasisMarker
from simplibs.markdown.presets.emphasis import BOLD_ITALIC


def test_bold_italic_builds_an_emphasis_of_this_kind() -> None:
    node = BOLD_ITALIC("x")

    assert isinstance(node, Emphasis)
    assert node.kind is EmphasisKind.STRONG_EM
    assert node.marker is EmphasisMarker.ASTERISK
    assert node.node_level is NodeLevel.INLINE


def test_bold_italic_writes_the_marker_around_the_text() -> None:
    assert BOLD_ITALIC("x").to_text() == "***x***"


def test_bold_italic_example_from_the_docstring() -> None:
    result = "Read " + BOLD_ITALIC("this") + " first."

    assert isinstance(result, InlineJoin)
    assert result.to_text() == "Read ***this*** first."


def test_bold_italic_underscore_marker() -> None:
    node = BOLD_ITALIC("x", EmphasisMarker.UNDERSCORE)

    assert node.marker is EmphasisMarker.UNDERSCORE
    assert node.to_text() == "___x___"


def test_bold_italic_marker_may_be_given_by_name() -> None:
    assert BOLD_ITALIC("x", marker=EmphasisMarker.UNDERSCORE).to_text() == "___x___"


def test_bold_italic_rejects_a_tilde_marker(subtests) -> None:
    assert_exception_function(
        subtests,
        BOLD_ITALIC,
        invalid_params=("x", EmphasisMarker.TILDE),
        exception_type=ParamError,
        error_name="MARKDOWN_EMPHASIS_MARKER_KIND_MISMATCH",
        value=EmphasisMarker.TILDE,
        verbose=False,
    )


@pytest.mark.parametrize("marker", ["*", "_", 1, True])
def test_bold_italic_rejects_a_marker_of_the_wrong_type(subtests, marker) -> None:
    assert_exception_function(
        subtests,
        BOLD_ITALIC,
        invalid_params=("x", marker),
        exception_type=ParamError,
        error_name="MARKDOWN_PARAM_INVALID_TYPE",
        label="parameter 'marker'",
        expected="EmphasisMarker",
        value=marker,
        verbose=False,
    )


@pytest.mark.parametrize(
    "inner, expected",
    [
        ("a*b", r"***a\*b***"),              # a string is content: escaped
        (InlineCode("c"), "***`c`***"),      # a node is written as it is
        (["a ", InlineCode("b")], "***a `b`***"),
        (" x ", " ***x*** "),                # edge whitespace moves outside the marks
    ],
)
def test_bold_italic_content(inner, expected) -> None:
    assert BOLD_ITALIC(inner).to_text() == expected


@pytest.mark.parametrize("inner", ["", "   ", "\t"])
def test_bold_italic_rejects_an_empty_content(subtests, inner) -> None:
    assert_exception_function(
        subtests,
        BOLD_ITALIC,
        invalid_params=(inner,),
        exception_type=ParamError,
        error_name="MARKDOWN_EMPHASIS_EMPTY_INNER",
        verbose=False,
    )
