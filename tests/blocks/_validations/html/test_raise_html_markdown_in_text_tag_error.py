import pytest
from simplibs.exception import ParamError
from simplibs.markdown.blocks._validations.html.raise_html_markdown_in_text_tag_error import raise_html_markdown_in_text_tag_error


def test_raise_html_markdown_in_text_tag_error() -> None:
    with pytest.raises(ParamError) as caught:
        raise_html_markdown_in_text_tag_error('summary')

    assert caught.value.error_name == "MARKDOWN_HTML_MARKDOWN_IN_TEXT_TAG"
    assert caught.value.value == 'summary'
