from enum import Enum
import pytest
from simplibs.markdown.blocks.enums import BreakChar


# The contract: every member and its value. A change here is a deliberate API change.
EXPECTED = {
    "DASH": "-",
    "ASTERISK": "*",
    "UNDERSCORE": "_",
}


def test_break_char_is_enum() -> None:
    assert issubclass(BreakChar, Enum)


def test_break_char_members_and_values() -> None:
    assert {member.name: member.value for member in BreakChar} == EXPECTED


def test_break_char_has_no_aliases() -> None:
    assert len(BreakChar.__members__) == len(BreakChar)


@pytest.mark.parametrize("name, value", EXPECTED.items())
def test_break_char_lookup(name, value) -> None:
    assert BreakChar[name].value == value
    assert BreakChar(value) is BreakChar[name]


@pytest.mark.parametrize("value", ["", "unknown", None, 0])
def test_break_char_rejects_unknown_value(value) -> None:
    with pytest.raises(ValueError):
        BreakChar(value)


@pytest.mark.parametrize("member", list(BreakChar))
def test_break_char_value_is_single_character(member) -> None:
    assert len(member.value) == 1
