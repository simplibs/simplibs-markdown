def normalize_newlines(text: str) -> str:
    """Turn every line ending into `\n`.

    Args:
        text: Any text.

    Returns:
        The text with `\r\n` and `\r` replaced by `\n`.
    """

    # 1. The pair goes first, so it does not become two line breaks
    return text.replace("\r\n", "\n").replace("\r", "\n")


_DESIGN_NOTES = """
# normalize_newlines — One Line Ending

## Purpose
Markdown reads a lone `\\r` as a line break, so escaping and prefixing that split on `\\n` could be bypassed.
"""
