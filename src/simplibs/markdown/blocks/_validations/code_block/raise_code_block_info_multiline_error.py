from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsMarkdownError


def raise_code_block_info_multiline_error(info: str) -> NoReturn:
    """Raise ParamError: A code block info string cannot contain a line break."""

    # 1. Raise structured ParamError
    raise ParamError(
        error_name="MARKDOWN_CODE_BLOCK_INFO_MULTILINE",
        label="code block info",
        value=info,
        problem="A code block info string cannot contain a line break.",
        expected="One line, usually the name of a language.",
        how_to_fix="Pass the language only, e.g. 'python'.",
        exception=(SimplibsMarkdownError, ValueError),
    )


_DESIGN_NOTES = """
# raise_code_block_info_multiline_error

## Purpose
The second line would become the first line of the code, or close the block.
"""
