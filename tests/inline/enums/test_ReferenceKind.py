from enum import Enum
import pytest
from simplibs.markdown.inline.enums import ReferenceKind


# The contract: every member and its value. A change here is a deliberate API change.
EXPECTED = {
    "MENTION": "mention",
    "TEAM": "team",
    "ISSUE": "issue",
    "REPO_ISSUE": "repo_issue",
    "COMMIT": "commit",
    "EMOJI": "emoji",
}


def test_reference_kind_is_enum() -> None:
    assert issubclass(ReferenceKind, Enum)


def test_reference_kind_members_and_values() -> None:
    assert {member.name: member.value for member in ReferenceKind} == EXPECTED


def test_reference_kind_has_no_aliases() -> None:
    assert len(ReferenceKind.__members__) == len(ReferenceKind)


@pytest.mark.parametrize("name, value", EXPECTED.items())
def test_reference_kind_lookup(name, value) -> None:
    assert ReferenceKind[name].value == value
    assert ReferenceKind(value) is ReferenceKind[name]


@pytest.mark.parametrize("value", ["", "unknown", None, 0])
def test_reference_kind_rejects_unknown_value(value) -> None:
    with pytest.raises(ValueError):
        ReferenceKind(value)


@pytest.mark.parametrize("member", list(ReferenceKind))
def test_reference_kind_value_is_lowercase_name(member) -> None:
    assert member.value == member.name.lower()
