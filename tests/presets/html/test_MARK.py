import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.markdown.base_class.enums import NodeLevel
from simplibs.markdown.blocks.Html import Html
from simplibs.markdown.blocks.Paragraph import Paragraph
from simplibs.markdown.blocks.enums import HtmlMode
from simplibs.markdown.inline.InlineCode import InlineCode
from simplibs.markdown.inline.InlineJoin import InlineJoin
from simplibs.markdown.presets.html import MARK


def test_mark_builds_an_inline_html_tag() -> None:
    node = MARK("x")

    assert isinstance(node, Html)
    assert node.tag == "mark"
    assert node.mode is HtmlMode.INLINE
    assert node.node_level is NodeLevel.INLINE


def test_mark_example_from_the_docstring() -> None:
    result = "This is " + MARK("important") + "."

    assert isinstance(result, InlineJoin)
    assert result.to_text() == "This is <mark>important</mark>."


@pytest.mark.parametrize(
    "inner, expected",
    [
        ("x", "<mark>x</mark>"),
        ("", "<mark></mark>"),
        ("a*b", r"<mark>a\*b</mark>"),                 # a string is content: escaped
        (InlineCode("c"), "<mark>`c`</mark>"),         # a node is written as it is
        (["a", InlineCode("b")], "<mark>a`b`</mark>"), # a list is one line
    ],
)
def test_verify_how_the_content_is_written_between_the_tags(inner, expected) -> None:
    node = MARK(inner)

    assert node.to_lines() == (expected,)
    assert node.to_text() == expected


def test_mark_rejects_a_block_as_content(subtests) -> None:
    block = Paragraph("a")

    assert_exception_function(
        subtests,
        MARK,
        invalid_params=(block,),
        exception_type=ParamError,
        error_name="MARKDOWN_BLOCK_IN_INLINE",
        value=block,
        verbose=False,
    )


@pytest.mark.parametrize("value", [42, 3.14, True, {"a": 1}])
def test_mark_rejects_content_that_is_not_content(subtests, value) -> None:
    assert_exception_function(
        subtests,
        MARK,
        invalid_params=(value,),
        exception_type=ParamError,
        error_name="MARKDOWN_NODE_NOT_MARKDOWN",
        value=value,
        verbose=False,
    )
