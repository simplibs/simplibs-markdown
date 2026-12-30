from enum import Enum
import pytest
from simplibs.markdown.inline.enums import LinkKind


# The contract: every member and its value. A change here is a deliberate API change.
EXPECTED = {
    "INLINE": "inline",
    "REFERENCE": "reference",
    "COLLAPSED": "collapsed",
    "SHORTCUT": "shortcut",
    "AUTOLINK": "autolink",
    "BARE": "bare",
}


def test_link_kind_is_enum() -> None:
    assert issubclass(LinkKind, Enum)


def test_link_kind_members_and_values() -> None:
    assert {member.name: member.value for member in LinkKind} == EXPECTED


def test_link_kind_has_no_aliases() -> None:
    assert len(LinkKind.__members__) == len(LinkKind)


@pytest.mark.parametrize("name, value", EXPECTED.items())
def test_link_kind_lookup(name, value) -> None:
    assert LinkKind[name].value == value
    assert LinkKind(value) is LinkKind[name]


@pytest.mark.parametrize("value", ["", "unknown", None, 0])
def test_link_kind_rejects_unknown_value(value) -> None:
    with pytest.raises(ValueError):
        LinkKind(value)


@pytest.mark.parametrize("member", list(LinkKind))
def test_link_kind_value_is_lowercase_name(member) -> None:
    assert member.value == member.name.lower()
