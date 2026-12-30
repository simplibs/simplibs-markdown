from types import MappingProxyType

import pytest
from simplibs.markdown._common.enums import LineBreakStyle
from simplibs.markdown.inline._helpers import LINE_BREAKS

EXPECTED = {
    LineBreakStyle.SPACES: "  \n",
    LineBreakStyle.BACKSLASH: "\\\n",
    LineBreakStyle.HTML: "<br>",
}


def test_line_breaks_is_read_only() -> None:
    assert isinstance(LINE_BREAKS, MappingProxyType)

    with pytest.raises(TypeError):
        LINE_BREAKS[LineBreakStyle.HTML] = "<br/>"


def test_line_breaks_content() -> None:
    assert dict(LINE_BREAKS) == EXPECTED


def test_line_breaks_covers_every_style() -> None:
    assert set(LINE_BREAKS) == set(LineBreakStyle)


@pytest.mark.parametrize("style", [LineBreakStyle.SPACES, LineBreakStyle.BACKSLASH])
def test_line_breaks_ending_styles_end_the_line(style) -> None:
    assert LINE_BREAKS[style].endswith("\n")


def test_line_breaks_html_stays_inside_the_line() -> None:
    assert "\n" not in LINE_BREAKS[LineBreakStyle.HTML]
