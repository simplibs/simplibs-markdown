import pytest
from simplibs.exception import ParamError
from simplibs.markdown.blocks._validations.html.raise_html_raw_text_terminator_error import raise_html_raw_text_terminator_error


def test_raise_html_raw_text_terminator_error() -> None:
    with pytest.raises(ParamError) as caught:
        raise_html_raw_text_terminator_error('</script>')

    assert caught.value.error_name == "MARKDOWN_HTML_RAW_TEXT_TERMINATOR"
    assert caught.value.value == '</script>'
