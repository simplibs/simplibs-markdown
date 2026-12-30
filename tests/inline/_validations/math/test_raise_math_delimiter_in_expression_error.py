import pytest
from simplibs.exception import ParamError
from simplibs.markdown.inline._validations.math.raise_math_delimiter_in_expression_error import raise_math_delimiter_in_expression_error


def test_raise_math_delimiter_in_expression_error() -> None:
    with pytest.raises(ParamError) as caught:
        raise_math_delimiter_in_expression_error('a$b')

    assert caught.value.error_name == "MARKDOWN_MATH_DELIMITER_IN_EXPRESSION"
    assert caught.value.value == 'a$b'
