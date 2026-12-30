from enum import Enum
import pytest
from simplibs.markdown.containers.enums import AlertKind


# The contract: every member and its value. A change here is a deliberate API change.
EXPECTED = {
    "NOTE": "NOTE",
    "TIP": "TIP",
    "IMPORTANT": "IMPORTANT",
    "WARNING": "WARNING",
    "CAUTION": "CAUTION",
}


def test_alert_kind_is_enum() -> None:
    assert issubclass(AlertKind, Enum)


def test_alert_kind_members_and_values() -> None:
    assert {member.name: member.value for member in AlertKind} == EXPECTED


def test_alert_kind_has_no_aliases() -> None:
    assert len(AlertKind.__members__) == len(AlertKind)


@pytest.mark.parametrize("name, value", EXPECTED.items())
def test_alert_kind_lookup(name, value) -> None:
    assert AlertKind[name].value == value
    assert AlertKind(value) is AlertKind[name]


@pytest.mark.parametrize("value", ["", "unknown", None, 0])
def test_alert_kind_rejects_unknown_value(value) -> None:
    with pytest.raises(ValueError):
        AlertKind(value)


@pytest.mark.parametrize("member", list(AlertKind))
def test_alert_kind_value_is_name_in_capitals(member) -> None:
    assert member.value == member.name
    assert member.value.isupper()
