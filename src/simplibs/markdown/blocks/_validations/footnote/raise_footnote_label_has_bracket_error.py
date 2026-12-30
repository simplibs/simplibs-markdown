from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsMarkdownError


def raise_footnote_label_has_bracket_error(label: str) -> NoReturn:
    """Raise ParamError: A footnote label cannot contain '[' or ']'."""

    # 1. Raise structured ParamError
    raise ParamError(
        error_name="MARKDOWN_FOOTNOTE_LABEL_HAS_BRACKET",
        label="footnote label",
        value=label,
        problem="A footnote label cannot contain '[' or ']'.",
        expected="A label such as '1' or 'note-a'.",
        how_to_fix="Remove the brackets from the label.",
        exception=(SimplibsMarkdownError, ValueError),
    )


_DESIGN_NOTES = """
# raise_footnote_label_has_bracket_error

## Purpose
A bracket ends the marker early.
"""
