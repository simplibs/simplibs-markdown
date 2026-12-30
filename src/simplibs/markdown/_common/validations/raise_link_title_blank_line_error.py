from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ...exceptions import SimplibsMarkdownError


def raise_link_title_blank_line_error(title: str) -> NoReturn:
    """Raise ParamError: A link title cannot contain a blank line."""

    # 1. Raise structured ParamError
    raise ParamError(
        error_name="MARKDOWN_LINK_TITLE_BLANK_LINE",
        label="link title",
        value=title,
        problem="A link title cannot contain a blank line.",
        expected="A title without empty lines.",
        how_to_fix="Remove the empty lines from the title.",
        exception=(SimplibsMarkdownError, ValueError),
    )


_DESIGN_NOTES = """
# raise_link_title_blank_line_error

## Purpose
A blank line ends the paragraph, and the link with it. Used by `Link` and `LinkDefinition`.
"""
