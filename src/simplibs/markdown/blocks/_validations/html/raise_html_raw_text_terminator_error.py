from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsMarkdownError


def raise_html_raw_text_terminator_error(text: str) -> NoReturn:
    """Raise ParamError: The content of script or style cannot contain its closing tag."""

    # 1. Raise structured ParamError
    raise ParamError(
        error_name="MARKDOWN_HTML_RAW_TEXT_TERMINATOR",
        label="script or style content",
        value=text,
        problem="The content of script or style cannot contain its closing tag.",
        expected="Code without '</script' or '</style'.",
        how_to_fix="Split the closing tag inside the code.",
        exception=(SimplibsMarkdownError, ValueError),
    )


_DESIGN_NOTES = """
# raise_html_raw_text_terminator_error

## Purpose
The text is written verbatim, so the closing tag would end the element early.
"""
