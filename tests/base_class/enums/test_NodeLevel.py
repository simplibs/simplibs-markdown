from enum import Enum
import pytest
from simplibs.markdown.base_class.enums import NodeLevel


# The contract: every member and its value. A change here is a deliberate API change.
EXPECTED = {
    "INLINE": "inline",
    "BLOCK": "block",
}


def test_node_level_is_enum() -> None:
    assert issubclass(NodeLevel, Enum)


def test_node_level_members_and_values() -> None:
    assert {member.name: member.value for member in NodeLevel} == EXPECTED


def test_node_level_has_no_aliases() -> None:
    assert len(NodeLevel.__members__) == len(NodeLevel)


@pytest.mark.parametrize("name, value", EXPECTED.items())
def test_node_level_lookup(name, value) -> None:
    assert NodeLevel[name].value == value
    assert NodeLevel(value) is NodeLevel[name]


@pytest.mark.parametrize("value", ["", "unknown", None, 0])
def test_node_level_rejects_unknown_value(value) -> None:
    with pytest.raises(ValueError):
        NodeLevel(value)


@pytest.mark.parametrize("member", list(NodeLevel))
def test_node_level_value_is_lowercase_name(member) -> None:
    assert member.value == member.name.lower()
