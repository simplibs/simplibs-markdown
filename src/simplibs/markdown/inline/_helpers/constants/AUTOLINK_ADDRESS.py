import re
from typing import Final


AUTOLINK_ADDRESS: Final = re.compile(
    r"[A-Za-z][A-Za-z0-9+.\-]{1,31}:[^<>\x00-\x20]*"
    r"|[A-Za-z0-9.!#$%&'*+/=?^_`{|}~\-]+@[A-Za-z0-9](?:[A-Za-z0-9\-]{0,61}[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9](?:[A-Za-z0-9\-]{0,61}[A-Za-z0-9])?)*"
)
"""What CommonMark accepts between `<` and `>` as a link: a URI with a scheme, or an e-mail address."""
