import pytest

markdown_it = pytest.importorskip("markdown_it")
from simplibs.markdown import (
    BULLET_LIST, H2, NUMBERED_LIST, RULE, CodeBlock, HeadingStyle, Html, LinkDefinition,
    List, ListItem, Paragraph, Quote, Table,
)


BLOCKS = {
    "paragraph": lambda: Paragraph("p"),
    "quote": lambda: Quote("q"),
    "list": lambda: BULLET_LIST("l"),
    "ordered": lambda: NUMBERED_LIST("o", start=3),
    "table": lambda: Table(["h"], [["1"]]),
    "code": lambda: CodeBlock("c"),
    "indented": lambda: CodeBlock("i", indented=True),
    "rule": lambda: RULE,
    "setext": lambda: H2("s", HeadingStyle.SETEXT),
    "div": lambda: Html("div", "d"),
    "link": lambda: LinkDefinition("x", "u"),
}


def structure(text: str) -> list[str]:
    """Block tokens of a document, without the tight or loose difference."""

    parser = markdown_it.MarkdownIt("commonmark").enable("table")
    return [token.type for token in parser.parse(text) if token.level and not token.type.startswith("paragraph")]


@pytest.mark.parametrize("second", BLOCKS)
@pytest.mark.parametrize("first", BLOCKS)
def test_item_keeps_its_structure(first, second) -> None:
    item = ListItem(BLOCKS[first](), BLOCKS[second]())
    expected = List(item, tight=False).to_text()

    assert structure(BULLET_LIST(item).to_text()) == structure(expected)
