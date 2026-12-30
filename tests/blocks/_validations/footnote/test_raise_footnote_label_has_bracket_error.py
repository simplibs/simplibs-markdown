import pytest
from simplibs.exception import ParamError
from simplibs.markdown.blocks._validations.footnote.raise_footnote_label_has_bracket_error import raise_footnote_label_has_bracket_error


def test_raise_footnote_label_has_bracket_error() -> None:
    with pytest.raises(ParamError) as caught:
        raise_footnote_label_has_bracket_error('a]')

    assert caught.value.error_name == "MARKDOWN_FOOTNOTE_LABEL_HAS_BRACKET"
    assert caught.value.value == 'a]'
