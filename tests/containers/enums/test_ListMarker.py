from enum import Enum
import pytest
from simplibs.markdown.containers.enums import ListMarker


# The contract: every member and its value. A change here is a deliberate API change.
EXPECTED = {
    "DASH": "-",
    "ASTERISK": "*",
    "PLUS": "+",
    "DOT": ".",
    "PAREN": ")",
}


def test_list_marker_is_enum() -> None:
    assert issubclass(ListMarker, Enum)


def test_list_marker_members_and_values() -> None:
    assert {member.name: member.value for member in ListMarker} == EXPECTED


def test_list_marker_has_no_aliases() -> None:
    assert len(ListMarker.__members__) == len(ListMarker)


@pytest.mark.parametrize("name, value", EXPECTED.items())
def test_list_marker_lookup(name, value) -> None:
    assert ListMarker[name].value == value
    assert ListMarker(value) is ListMarker[name]


@pytest.mark.parametrize("value", ["", "unknown", None, 0])
def test_list_marker_rejects_unknown_value(value) -> None:
    with pytest.raises(ValueError):
        ListMarker(value)


@pytest.mark.parametrize("member", list(ListMarker))
def test_list_marker_value_is_single_character(member) -> None:
    assert len(member.value) == 1
