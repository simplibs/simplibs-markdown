import pytest
from simplibs.exception import ParamError
from simplibs.markdown.blocks._helpers import RAW_TAGS


def test_verify_what_belongs_to_the_set() -> None:
    assert "summary" in RAW_TAGS
    assert "span" not in RAW_TAGS
