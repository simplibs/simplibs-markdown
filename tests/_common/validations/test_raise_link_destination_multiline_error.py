import pytest
from simplibs.exception import ParamError
from simplibs.markdown._common.validations.raise_link_destination_multiline_error import raise_link_destination_multiline_error


def test_raise_link_destination_multiline_error() -> None:
    with pytest.raises(ParamError) as caught:
        raise_link_destination_multiline_error('a\nb')

    assert caught.value.error_name == "MARKDOWN_LINK_DESTINATION_MULTILINE"
    assert caught.value.value == 'a\nb'
