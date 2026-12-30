from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsMarkdownError


def raise_link_destination_whitespace_error(dest: str) -> NoReturn:
    """Raise ParamError: An autolink or a bare URL cannot contain spaces, control characters or angle brackets."""

    # 1. Raise structured ParamError
    raise ParamError(
        error_name="MARKDOWN_LINK_DESTINATION_WHITESPACE",
        label="autolink or bare URL",
        value=dest,
        problem="An autolink or a bare URL cannot contain spaces, control characters or angle brackets.",
        expected="An address such as 'https://example.com/a%20b'.",
        how_to_fix="Percent-encode the character, or use an inline link.",
        exception=(SimplibsMarkdownError, ValueError),
    )


_DESIGN_NOTES = """
# raise_link_destination_whitespace_error

## Purpose
These two forms have no way to quote their address, so such a character ends it.
"""
