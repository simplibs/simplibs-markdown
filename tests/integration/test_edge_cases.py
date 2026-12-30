import pytest
from simplibs.exception import ParamError
from simplibs.markdown import *


@pytest.mark.parametrize("node, expected", [
    ("Wow!" + Link("d", "u"), r"Wow\![d](u)"),
    ("Wow!" + Link("d", "u", image=True), "Wow!![d](u)"),
    (Paragraph("a | b", "|---|"), "a | b\n" + r"|\---|"),
    (DETAILS("a_b", "x"), "<details>\n\n<summary>a_b</summary>\n\nx\n\n</details>"),
    (Html("div", BOLD("x")), "<div>\n\n**x**\n\n</div>"),
    (Html("div", "a\n\n<b"), "<div>a\n&lt;b</div>"),
    (Html("script", "a < b"), "<script>a < b</script>"),
    (Quote(Html("div", "a\nb")), "> <div>a\n> b</div>"),
    (Math(r"\$5"), r"$\$5$"),
])
def test_verify_input_that_used_to_break_the_structure(node, expected) -> None:
    assert node.to_text() == expected


@pytest.mark.parametrize(("build", "error_name"), [
    (lambda: DETAILS(BOLD("x"), "y"), "MARKDOWN_HTML_MARKDOWN_IN_TEXT_TAG"),
    (lambda: Html("script", "</SCRIPT>"), "MARKDOWN_HTML_RAW_TEXT_TERMINATOR"),
    (lambda: AUTOLINK("a b"), "MARKDOWN_LINK_DESTINATION_WHITESPACE"),
    (lambda: BARE_URL("a<b"), "MARKDOWN_LINK_DESTINATION_WHITESPACE"),
    (lambda: Link("t", "a\nb"), "MARKDOWN_LINK_DESTINATION_MULTILINE"),
    (lambda: Link("t", "u", title="a\n\nb"), "MARKDOWN_LINK_TITLE_BLANK_LINE"),
    (lambda: LinkDefinition("l", "a\nb"), "MARKDOWN_LINK_DESTINATION_MULTILINE"),
    (lambda: LinkDefinition("l", "u", title="a\n\nb"), "MARKDOWN_LINK_TITLE_BLANK_LINE"),
    (lambda: CodeBlock("x", "py\nz"), "MARKDOWN_CODE_BLOCK_INFO_MULTILINE"),
    (lambda: Footnote("a]b", "n"), "MARKDOWN_FOOTNOTE_LABEL_HAS_BRACKET"),
    (lambda: Math("a$b"), "MARKDOWN_MATH_DELIMITER_IN_EXPRESSION"),
    (lambda: Math("a\n\nb"), "MARKDOWN_MATH_DELIMITER_IN_EXPRESSION"),
    (lambda: COMMENT("a --!> b"), "MARKDOWN_HTML_COMMENT_TERMINATOR"),
    (lambda: Math("a", display="no"), "MARKDOWN_PARAM_INVALID_TYPE"),
    (lambda: Text("a", escape="no"), "MARKDOWN_PARAM_INVALID_TYPE"),
    (lambda: Link("a", "u", image=1), "MARKDOWN_PARAM_INVALID_TYPE"),
    (lambda: List("a", tight=1), "MARKDOWN_PARAM_INVALID_TYPE"),
    (lambda: List("a", ordered="yes"), "MARKDOWN_PARAM_INVALID_TYPE"),
    (lambda: CodeBlock("x", indented="no"), "MARKDOWN_PARAM_INVALID_TYPE"),
    (lambda: Document("a", final_newline="no"), "MARKDOWN_PARAM_INVALID_TYPE"),
])
def test_verify_input_that_cannot_be_written_correctly_raises(build, error_name: str) -> None:
    with pytest.raises(ParamError) as caught:
        build()
    assert caught.value.error_name == error_name
