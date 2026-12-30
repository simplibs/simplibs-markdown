from html import escape as html_escape
# Outers
from ...base_class import Markdown
from ..._common.enums import LineBreakStyle
from ...inline import Entity, InlineJoin, LineBreak, Text
# Inners
from .build_html_open_tag import build_html_open_tag
from .constants.VOID_TAGS import VOID_TAGS


def render_raw_html(node: Markdown) -> str | None:
    """Write an inline node as HTML, for a place where Markdown is not read.

    Args:
        node: An inline node.

    Returns:
        The HTML, or `None` when the node has no HTML form here.
    """

    # 1. Lazy (upward) — `Html` imports this package
    from ..Html import Html

    # 2. Text is escaped for HTML; `escape=False` stays verbatim
    if isinstance(node, Text):
        return html_escape(node.value, quote=False) if node.escape else node.value
    if isinstance(node, Entity):
        return node.to_inline()
    if isinstance(node, LineBreak):
        return node.to_inline() if node.style is LineBreakStyle.HTML else None

    # 3. A join is its parts, when all of them have an HTML form
    if isinstance(node, InlineJoin):
        parts = [render_raw_html(part) for part in node.parts]
        return None if None in parts else "".join(parts)

    # 4. An inline tag is written with its content in the same way
    if isinstance(node, Html):
        opening = build_html_open_tag(node.tag, node.attrs)
        if node.tag in VOID_TAGS:
            return opening
        inner = "" if node.content is None else render_raw_html(node.content)
        return None if inner is None else f"{opening}{inner}</{node.tag}>"

    return None


_DESIGN_NOTES = """
# render_raw_html — Content of a Raw HTML Block

## Purpose
Inside `<summary>` or `<div>` a Markdown escape would be shown literally, so the content is written as HTML.
"""
