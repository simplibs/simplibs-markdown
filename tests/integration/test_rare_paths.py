import pytest

from simplibs.markdown import Html, HtmlMode, InlineJoin, InlineMarkdown, Markdown, SimplibsMarkdownError, Text


@pytest.mark.parametrize("method", [Markdown.to_lines, InlineMarkdown.to_inline])
def test_an_abstract_method_has_no_body_of_its_own(method) -> None:
    with pytest.raises(NotImplementedError):
        method(Text("a"))


@pytest.mark.parametrize("tag", ["script", "style"])
def test_a_node_is_refused_in_a_script_or_a_style(tag: str) -> None:
    with pytest.raises(SimplibsMarkdownError) as caught:
        Html(tag, Text("a"))
    assert caught.value.error_name == "MARKDOWN_HTML_MARKDOWN_IN_TEXT_TAG"


def test_a_void_tag_stands_inside_a_raw_line() -> None:
    assert "<br" in "\n".join(Html("pre", Html("br", mode=HtmlMode.INLINE)).to_lines())


def test_an_empty_part_adds_nothing_to_a_line() -> None:
    assert InlineJoin("a", "", "b").to_inline() == "ab"
