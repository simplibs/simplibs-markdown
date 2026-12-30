import pytest
from simplibs.exception import ParamError
from simplibs.markdown._common.validations.raise_link_title_blank_line_error import raise_link_title_blank_line_error


def test_raise_link_title_blank_line_error() -> None:
    with pytest.raises(ParamError) as caught:
        raise_link_title_blank_line_error('a\n\nb')

    assert caught.value.error_name == "MARKDOWN_LINK_TITLE_BLANK_LINE"
    assert caught.value.value == 'a\n\nb'
