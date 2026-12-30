from enum import Enum
import pytest
from simplibs.markdown.inline.enums import EmphasisKind


# The contract: every member and its value. A change here is a deliberate API change.
EXPECTED = {
    "EM": "em",
    "STRONG": "strong",
    "STRONG_EM": "strong_em",
    "STRIKE": "strike",
}


def test_emphasis_kind_is_enum() -> None:
    assert issubclass(EmphasisKind, Enum)


def test_emphasis_kind_members_and_values() -> None:
    assert {member.name: member.value for member in EmphasisKind} == EXPECTED


def test_emphasis_kind_has_no_aliases() -> None:
    assert len(EmphasisKind.__members__) == len(EmphasisKind)


@pytest.mark.parametrize("name, value", EXPECTED.items())
def test_emphasis_kind_lookup(name, value) -> None:
    assert EmphasisKind[name].value == value
    assert EmphasisKind(value) is EmphasisKind[name]


@pytest.mark.parametrize("value", ["", "unknown", None, 0])
def test_emphasis_kind_rejects_unknown_value(value) -> None:
    with pytest.raises(ValueError):
        EmphasisKind(value)


@pytest.mark.parametrize("member", list(EmphasisKind))
def test_emphasis_kind_value_is_lowercase_name(member) -> None:
    assert member.value == member.name.lower()
