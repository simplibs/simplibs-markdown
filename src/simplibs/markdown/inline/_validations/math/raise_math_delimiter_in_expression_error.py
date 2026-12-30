from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsMarkdownError


def raise_math_delimiter_in_expression_error(expr: str) -> NoReturn:
    """Raise ParamError: A math expression cannot contain an unescaped '$' or a blank line."""

    # 1. Raise structured ParamError
    raise ParamError(
        error_name="MARKDOWN_MATH_DELIMITER_IN_EXPRESSION",
        label="math expression",
        value=expr,
        problem="A math expression cannot contain an unescaped '$' or a blank line.",
        expected="A LaTeX expression, a literal dollar written as '\\\\$'.",
        how_to_fix="Escape the dollar sign and remove empty lines.",
        exception=(SimplibsMarkdownError, ValueError),
    )


_DESIGN_NOTES = """
# raise_math_delimiter_in_expression_error

## Purpose
Either one ends the formula too early.
"""
