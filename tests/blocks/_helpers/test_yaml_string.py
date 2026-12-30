import pytest
from simplibs.exception import ParamError
from simplibs.markdown.blocks._helpers import yaml_string


@pytest.mark.parametrize("text, expected", [
    ("a", '"a"'), ("ž", '"ž"'), ("\x7f", r'"\u007f"'), ("\x85", r'"\u0085"'), ("\u2028", r'"\u2028"'),
])
def test_verify_characters_yaml_rejects_or_folds_are_escaped(text, expected) -> None:
    assert yaml_string(text) == expected
