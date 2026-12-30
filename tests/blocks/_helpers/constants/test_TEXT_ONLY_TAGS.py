import pytest
from simplibs.exception import ParamError
from simplibs.markdown.blocks._helpers import TEXT_ONLY_TAGS


def test_TEXT_ONLY_TAGS() -> None:
    assert "summary" in TEXT_ONLY_TAGS
    assert "div" not in TEXT_ONLY_TAGS
