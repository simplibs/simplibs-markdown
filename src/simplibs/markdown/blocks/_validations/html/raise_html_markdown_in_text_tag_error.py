from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsMarkdownError


def raise_html_markdown_in_text_tag_error(tag: str) -> NoReturn:
    """Raise ParamError: Markdown is not rendered inside this HTML tag."""

    # 1. Raise structured ParamError
    raise ParamError(
        error_name="MARKDOWN_HTML_MARKDOWN_IN_TEXT_TAG",
        label=f"content of <{tag}>",
        value=tag,
        problem="Markdown is not rendered inside this HTML tag.",
        expected="A string, or inline HTML such as KBD, SUP or SUB.",
        how_to_fix="Pass plain text, or use an inline Html node instead of Markdown formatting.",
        exception=(SimplibsMarkdownError, TypeError),
    )


_DESIGN_NOTES = """
# raise_html_markdown_in_text_tag_error

## Purpose
`<summary>`, `<p>` and similar tags show `**x**` literally, so the node is refused.
"""
