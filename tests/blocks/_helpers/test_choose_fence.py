import re

import pytest
from simplibs.markdown.blocks._helpers import choose_fence


@pytest.mark.parametrize(
    "code, char, expected",
    [
        # No run inside: the shortest fence of three
        ("code", "`", "```"),
        ("", "`", "```"),
        ("a`b", "`", "```"),
        ("a``b", "`", "```"),
        # A run of three needs a fence of four
        ("```", "`", "````"),
        ("a ``` b", "`", "````"),
        ("````", "`", "`````"),
        # The longest run counts
        ("``` and ````", "`", "`````"),
        ("```\n````\n``", "`", "`````"),
        # Tildes
        ("code", "~", "~~~"),
        ("~~~ x", "~", "~~~~"),
        ("~~~~~", "~", "~~~~~~"),
        # Only the chosen character counts
        ("```", "~", "~~~"),
        ("~~~~~~", "`", "```"),
    ],
)
def test_verify_the_fence_is_longer_than_any_run_of_its_character_inside_the_code(code, char, expected) -> None:
    assert choose_fence(code, char) == expected


def test_choose_fence_default_character_is_a_backtick() -> None:
    assert choose_fence("code") == "```"
    assert choose_fence("```") == "````"


@pytest.mark.parametrize("char", ["`", "~"])
@pytest.mark.parametrize(
    "code",
    ["", "x", "`", "``", "```", "````", "~", "~~~", "~~~~", "a```b````c", "```\n~~~\n```", "`~`~```~~~~"],
)
def test_choose_fence_cannot_be_closed_by_the_code(code, char) -> None:
    fence = choose_fence(code, char)

    assert len(fence) >= 3
    assert set(fence) == {char}
    assert all(len(run) < len(fence) for run in re.findall(re.escape(char) + "+", code))
