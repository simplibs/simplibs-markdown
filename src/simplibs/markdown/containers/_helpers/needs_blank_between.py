# Outers
from ...base_class import Markdown
from ...blocks import (
    CodeBlock,
    Footnote,
    Heading,
    Html,
    LinkDefinition,
    Paragraph,
    ThematicBreak,
)
from ...blocks.enums import BreakChar, HeadingStyle


def needs_blank_between(first: Markdown, second: Markdown) -> bool:
    """Say whether two blocks change their meaning without a blank line.

    Args:
        first: The upper block.
        second: The block right under it.

    Returns:
        `True` when the list holding them has to be loose.
    """

    # 1. Lazy (sideways) — the containers import this helper
    from ..List import List
    from ..Quote import Quote
    from ..Table import Table

    # 2. An HTML block runs on until a blank line
    if isinstance(first, Html):
        return True

    # 3. Two blocks of one kind merge
    if isinstance(second, (Quote, Table, List)) and type(first) is type(second):
        return True

    # 4. These continue the text above them: a paragraph, a list, a quote or a table
    open_ended = isinstance(first, (Paragraph, Quote, List, Table, LinkDefinition)) or isinstance(first, Footnote)
    if not open_ended:
        return False
    if isinstance(second, Table):
        return isinstance(first, (Quote, List))
    if isinstance(second, (Paragraph, LinkDefinition)):
        return True
    if isinstance(second, CodeBlock):
        return second.indented
    if isinstance(second, Heading):
        return second.style is HeadingStyle.SETEXT
    if isinstance(second, ThematicBreak):
        return second.char is BreakChar.DASH

    # 5. A list cannot interrupt a paragraph when it starts elsewhere than 1, or with an empty item
    if isinstance(second, List):
        return (second.ordered and second.start != 1) or not second.items[0].blocks

    return isinstance(second, Html)


_DESIGN_NOTES = """
# needs_blank_between — When a Tight List Cannot Stay Tight

## Purpose
Lazy continuation, setext underlines and merging blocks would change the structure of an item. `ListItem.needs_loose` asks about every pair of neighbours.
"""
