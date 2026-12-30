import pytest

from simplibs.markdown.inline._helpers.constants import AUTOLINK_ADDRESS


@pytest.mark.parametrize("address", ["https://example.com", "mailto:a@example.com", "urn:isbn:1", "name@example.com"])
def test_an_address_is_accepted(address: str) -> None:
    assert AUTOLINK_ADDRESS.fullmatch(address)


@pytest.mark.parametrize("address", ["example.com", "docs/a.md", "#top", "a:b", "@user"])
def test_anything_else_is_refused(address: str) -> None:
    assert not AUTOLINK_ADDRESS.fullmatch(address)
