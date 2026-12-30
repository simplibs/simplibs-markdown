import pytest
from simplibs.exception import ParamError
from simplibs.markdown.inline._validations.link.raise_link_destination_whitespace_error import raise_link_destination_whitespace_error


def test_raise_link_destination_whitespace_error() -> None:
    with pytest.raises(ParamError) as caught:
        raise_link_destination_whitespace_error('a b')

    assert caught.value.error_name == "MARKDOWN_LINK_DESTINATION_WHITESPACE"
    assert caught.value.value == 'a b'
