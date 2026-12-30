from typing import Final


RAW_TAGS: Final[frozenset[str]] = frozenset("""
    address article aside base basefont blockquote body caption center col colgroup dd details dialog dir
    div dl dt fieldset figcaption figure footer form frame frameset h1 h2 h3 h4 h5 h6 head header hr html
    iframe legend li link main menu menuitem nav noframes ol optgroup option p param pre script search
    section style summary table tbody td textarea tfoot th thead title tr track ul
""".split())
"""Tags that start an HTML block in CommonMark: Markdown is not read on their line."""


_DESIGN_NOTES = """
# RAW_TAGS — Where Markdown Is Not Read

## Purpose
Decides whether a string inside a tag is escaped as HTML or as Markdown.
"""
