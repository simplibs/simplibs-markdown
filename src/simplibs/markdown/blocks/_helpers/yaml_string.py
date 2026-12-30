import json
import re


def yaml_string(text: str) -> str:
    """Write a string as a double-quoted YAML scalar.

    Args:
        text: The string.

    Returns:
        The quoted string, with characters that YAML rejects or folds escaped.
    """

    # 1. JSON quoting is valid YAML; it leaves these characters as they are
    quoted = json.dumps(text, ensure_ascii=False)
    return re.sub(
        "[\x7f-\x9f\u2028\u2029\ud800-\udfff\ufeff\ufffe\uffff]",
        lambda match: f"\\u{ord(match.group()):04x}",
        quoted,
    )


_DESIGN_NOTES = """
# yaml_string — A String YAML Reads Back

## Purpose
Used by `yaml_inline` and `yaml_key`, so keys and values are quoted the same way.
"""
