import pytest
from simplibs.markdown.blocks._helpers import YAML_RESERVED


def test_yaml_reserved_is_a_frozenset() -> None:
    assert isinstance(YAML_RESERVED, frozenset)


def test_yaml_reserved_content() -> None:
    assert YAML_RESERVED == frozenset({"true", "false", "null", "yes", "no", "on", "off", "y", "n"})


@pytest.mark.parametrize("word", sorted(YAML_RESERVED))
def test_yaml_reserved_words_are_lowercase(word) -> None:
    assert word == word.casefold()
