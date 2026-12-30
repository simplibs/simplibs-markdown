import pytest
from simplibs.exception import ParamError
from simplibs.markdown._common.helpers import normalize_newlines
from simplibs.markdown import CodeBlock, Heading, InlineCode, Paragraph, Quote


@pytest.mark.parametrize("text, expected", [("a\r\nb", "a\nb"), ("a\rb", "a\nb"), ("a\n\rb", "a\n\nb"), ("ab", "ab")])
def test_verify_every_line_ending_becomes_a_line_feed(text, expected) -> None:
    assert normalize_newlines(text) == expected


def test_carriage_return_cannot_bypass_escaping() -> None:
    assert Paragraph("a\r# b").to_text() == "a\n\\# b"
    assert Quote(CodeBlock("a\r# b")).to_text() == "> ```\n> a\n> # b\n> ```"
    assert InlineCode("a\r\nb").to_text() == "`a b`"
    with pytest.raises(ParamError) as caught:
        Heading("a\rb")
    assert caught.value.error_name == "MARKDOWN_HEADING_MULTILINE"
