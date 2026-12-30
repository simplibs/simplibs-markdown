import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.markdown.base_class.enums import NodeLevel
from simplibs.markdown.blocks.Heading import Heading
from simplibs.markdown.blocks.enums import HeadingStyle
from simplibs.markdown.presets.emphasis import ITALIC
from simplibs.markdown.presets.headings import H5

HASHES = "#" * 5


def test_h5_builds_a_heading_of_level_5() -> None:
    node = H5("Title")

    assert isinstance(node, Heading)
    assert node.level == 5
    assert node.style is HeadingStyle.ATX
    assert node.node_level is NodeLevel.BLOCK


def test_h5_writes_as_many_hashes_as_its_level() -> None:
    assert H5("Title").to_lines() == (f"{HASHES} Title",)


def test_h5_closed_style() -> None:
    assert H5("Title", HeadingStyle.ATX_CLOSED).to_lines() == (f"{HASHES} Title {HASHES}",)


def test_h5_style_may_be_given_by_name() -> None:
    assert H5("Title", style=HeadingStyle.ATX_CLOSED).to_lines() == (f"{HASHES} Title {HASHES}",)


def test_h5_rejects_the_setext_style(subtests) -> None:
    assert_exception_function(
        subtests,
        H5,
        invalid_params=("Title", HeadingStyle.SETEXT),
        exception_type=ParamError,
        error_name="MARKDOWN_HEADING_SETEXT_LEVEL",
        value=5,
        verbose=False,
    )


@pytest.mark.parametrize(
    "inner, expected",
    [
        ("a *b*", HASHES + r" a \*b\*"),       # a string is content: escaped
        (ITALIC("b"), HASHES + " *b*"),         # a node is written as it is
        (["a ", ITALIC("b")], HASHES + " a *b*"),
        ("  Title  ", HASHES + " Title"),       # edge whitespace is dropped
    ],
)
def test_verify_how_the_content_of_the_heading_is_written(inner, expected) -> None:
    assert H5(inner).to_lines() == (expected,)


def test_h5_level_is_fixed_by_the_preset() -> None:
    with pytest.raises(TypeError):
        H5("Title", level=2)


@pytest.mark.parametrize("text", ["first\nsecond", "a \nb"])
def test_h5_rejects_text_on_more_lines(subtests, text) -> None:
    assert_exception_function(
        subtests,
        H5,
        invalid_params=(text,),
        exception_type=ParamError,
        error_name="MARKDOWN_HEADING_MULTILINE",
        value=text,
        verbose=False,
    )


@pytest.mark.parametrize("style", ["atx", None, 1, True])
def test_h5_rejects_a_style_of_the_wrong_type(subtests, style) -> None:
    assert_exception_function(
        subtests,
        H5,
        invalid_params=("Title", style),
        exception_type=ParamError,
        error_name="MARKDOWN_PARAM_INVALID_TYPE",
        label="parameter 'style'",
        expected="HeadingStyle",
        value=style,
        verbose=False,
    )
