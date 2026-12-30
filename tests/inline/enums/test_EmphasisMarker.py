from enum import Enum
import pytest
from simplibs.markdown.inline.enums import EmphasisMarker


# The contract: every member and its value. A change here is a deliberate API change.
EXPECTED = {
    "ASTERISK": "*",
    "UNDERSCORE": "_",
    "TILDE": "~",
}


def test_emphasis_marker_is_enum() -> None:
    assert issubclass(EmphasisMarker, Enum)


def test_emphasis_marker_members_and_values() -> None:
    assert {member.name: member.value for member in EmphasisMarker} == EXPECTED


def test_emphasis_marker_has_no_aliases() -> None:
    assert len(EmphasisMarker.__members__) == len(EmphasisMarker)


@pytest.mark.parametrize("name, value", EXPECTED.items())
def test_emphasis_marker_lookup(name, value) -> None:
    assert EmphasisMarker[name].value == value
    assert EmphasisMarker(value) is EmphasisMarker[name]


@pytest.mark.parametrize("value", ["", "unknown", None, 0])
def test_emphasis_marker_rejects_unknown_value(value) -> None:
    with pytest.raises(ValueError):
        EmphasisMarker(value)


@pytest.mark.parametrize("member", list(EmphasisMarker))
def test_emphasis_marker_value_is_single_character(member) -> None:
    assert len(member.value) == 1
