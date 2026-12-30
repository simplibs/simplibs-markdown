from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsMarkdownError


def raise_link_autolink_not_address_error(dest: str) -> NoReturn:
    """Raise ParamError when an autolink has neither a scheme nor the form of an e-mail.

    Args:
        dest: The rejected destination.
    """

    # 1. Raise structured ParamError wrapping a ValueError
    raise ParamError(
        error_name="MARKDOWN_LINK_AUTOLINK_NOT_ADDRESS",
        label="parameter 'dest'",
        value=dest,
        problem="An autolink needs an address with a scheme or an e-mail address.",
        expected="an address such as 'https://example.com' or 'name@example.com'",
        how_to_fix=(
            "Add the scheme ('https://' + address).",
            "Use an inline link with a text for a relative address.",
        ),
        exception=(SimplibsMarkdownError, ValueError),
    )


_DESIGN_NOTES = """
# raise_link_autolink_not_address_error — `<example.com>` Is Not a Link

## Purpose
A renderer makes a link of `<...>` only for a scheme or an e-mail address;
anything else stays plain text or is read as an HTML tag.
"""
