import pytest
from simplibs.exception import ParamError
from simplibs.markdown import BOLD, KBD, Entity, LineBreak, Text
from simplibs.markdown._common.enums import LineBreakStyle
from simplibs.markdown.blocks._helpers import render_raw_html


@pytest.mark.parametrize("node, expected", [
    (Text("a_<b"), "a_&lt;b"),
    (Text("<i>", escape=False), "<i>"),
    (Entity("nbsp"), "&nbsp;"),
    ("x " + KBD("a_b"), "x <kbd>a_b</kbd>"),
    (LineBreak(LineBreakStyle.HTML), "<br>"),
    (LineBreak(LineBreakStyle.BACKSLASH), None),
    (BOLD("x"), None),
    (KBD(BOLD("x")), None),
])
def test_render_raw_html(node, expected) -> None:
    assert render_raw_html(node) == expected
