import pytest
from simplibs.exception import ParamError
from simplibs.markdown.blocks._validations.code_block.raise_code_block_info_multiline_error import raise_code_block_info_multiline_error


def test_raise_code_block_info_multiline_error() -> None:
    with pytest.raises(ParamError) as caught:
        raise_code_block_info_multiline_error('a\nb')

    assert caught.value.error_name == "MARKDOWN_CODE_BLOCK_INFO_MULTILINE"
    assert caught.value.value == 'a\nb'
