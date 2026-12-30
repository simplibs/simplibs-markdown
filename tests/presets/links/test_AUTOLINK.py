import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.markdown.base_class.enums import NodeLevel
from simplibs.markdown.inline.InlineJoin import InlineJoin
from simplibs.markdown.inline.Link import Link
from simplibs.markdown.inline.enums import LinkKind
from simplibs.markdown.presets.links import AUTOLINK


def test_autolink_builds_a_link_of_this_kind() -> None:
    node = AUTOLINK("https://example.com")

    assert isinstance(node, Link)
    assert node.kind is LinkKind.AUTOLINK
    assert node.image is False
    assert node.text is None
    assert node.dest == "https://example.com"
    assert node.node_level is NodeLevel.INLINE


def test_autolink_example_from_the_docstring() -> None:
    assert AUTOLINK("https://example.com").to_text() == "<https://example.com>"


@pytest.mark.parametrize(
    "url, expected",
    [
        ("https://example.com", "<https://example.com>"),
        ("https://example.com/a?b=c&d=e", "<https://example.com/a?b=c&d=e>"),
        ("mailto:me@example.com", "<mailto:me@example.com>"),
    ],
)
def test_verify_the_address_is_written_as_it_is(url, expected) -> None:
    assert AUTOLINK(url).to_text() == expected


def test_autolink_stands_inside_a_line() -> None:
    result = "See " + AUTOLINK("https://example.com") + "."

    assert isinstance(result, InlineJoin)
    assert result.to_text() == "See <https://example.com>."


@pytest.mark.parametrize("url", ["", None])
def test_autolink_rejects_an_empty_url(subtests, url) -> None:
    assert_exception_function(
        subtests,
        AUTOLINK,
        invalid_params=(url,),
        exception_type=ParamError,
        error_name="MARKDOWN_LINK_EMPTY_DESTINATION",
        value=url,
        verbose=False,
    )


@pytest.mark.parametrize("url", [42, 3.14, True, ["u"], b"u"])
def test_autolink_rejects_a_url_that_is_not_a_string(subtests, url) -> None:
    assert_exception_function(
        subtests,
        AUTOLINK,
        invalid_params=(url,),
        exception_type=ParamError,
        error_name="MARKDOWN_PARAM_INVALID_TYPE",
        label="parameter 'dest'",
        expected="str",
        value=url,
        verbose=False,
    )
