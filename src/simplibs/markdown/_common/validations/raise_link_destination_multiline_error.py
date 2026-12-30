from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ...exceptions import SimplibsMarkdownError


def raise_link_destination_multiline_error(dest: str) -> NoReturn:
    """Raise ParamError: A link destination cannot contain a line break."""

    # 1. Raise structured ParamError
    raise ParamError(
        error_name="MARKDOWN_LINK_DESTINATION_MULTILINE",
        label="link destination",
        value=dest,
        problem="A link destination cannot contain a line break.",
        expected="A URL or a path on one line.",
        how_to_fix="Remove the line break, or write it as %0A.",
        exception=(SimplibsMarkdownError, ValueError),
    )


_DESIGN_NOTES = """
# raise_link_destination_multiline_error

## Purpose
A line break ends the link. Used by `Link` and `LinkDefinition`.
"""
