import pytest
from simplibs.exception import ParamError

from simplibs.markdown import AUTOLINK, Link, LinkKind, MarkdownText, SimplibsMarkdownError
from simplibs.markdown.inline._validations.link import raise_link_autolink_not_address_error


def test_the_error_is_a_param_error_with_the_mark() -> None:
    with pytest.raises(ParamError) as caught:
        raise_link_autolink_not_address_error("example.com")
    assert caught.value.error_name == "MARKDOWN_LINK_AUTOLINK_NOT_ADDRESS"

    assert isinstance(caught.value, SimplibsMarkdownError)
    assert isinstance(caught.value, ValueError)


def test_an_autolink_without_a_scheme_is_refused() -> None:
    with pytest.raises(SimplibsMarkdownError) as caught:
        AUTOLINK("example.com")
    assert caught.value.error_name == "MARKDOWN_LINK_AUTOLINK_NOT_ADDRESS"


def test_an_email_autolink_is_written() -> None:
    assert str(MarkdownText(AUTOLINK("name@example.com"))).strip() == "<name@example.com>"


def test_a_bare_url_is_not_held_to_the_rule() -> None:
    assert Link(dest="www.example.com", kind=LinkKind.BARE).to_inline() == "www.example.com"
