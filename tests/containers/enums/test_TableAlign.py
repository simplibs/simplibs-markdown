from enum import Enum
import pytest
from simplibs.markdown.containers.enums import TableAlign


# The contract: every member and its value. A change here is a deliberate API change.
EXPECTED = {
    "NONE": "none",
    "LEFT": "left",
    "CENTER": "center",
    "RIGHT": "right",
}


def test_table_align_is_enum() -> None:
    assert issubclass(TableAlign, Enum)


def test_table_align_members_and_values() -> None:
    assert {member.name: member.value for member in TableAlign} == EXPECTED


def test_table_align_has_no_aliases() -> None:
    assert len(TableAlign.__members__) == len(TableAlign)


@pytest.mark.parametrize("name, value", EXPECTED.items())
def test_table_align_lookup(name, value) -> None:
    assert TableAlign[name].value == value
    assert TableAlign(value) is TableAlign[name]


@pytest.mark.parametrize("value", ["", "unknown", None, 0])
def test_table_align_rejects_unknown_value(value) -> None:
    with pytest.raises(ValueError):
        TableAlign(value)


@pytest.mark.parametrize("member", list(TableAlign))
def test_table_align_value_is_lowercase_name(member) -> None:
    assert member.value == member.name.lower()
