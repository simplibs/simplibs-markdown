import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.markdown.base_class.enums import NodeLevel
from simplibs.markdown.blocks.CodeBlock import CodeBlock
from simplibs.markdown.blocks.enums import FenceChar
from simplibs.markdown.presets.code import TOPOJSON


def test_topojson_builds_a_fenced_code_block_with_this_info() -> None:
    node = TOPOJSON("x")

    assert isinstance(node, CodeBlock)
    assert node.info == "topojson"
    assert node.fence is FenceChar.BACKTICK
    assert node.indented is False
    assert node.node_level is NodeLevel.BLOCK


def test_topojson_example_from_the_docstring() -> None:
    assert TOPOJSON('{"type": "Topology", "objects": {}}').to_lines() == ("```topojson", '{"type": "Topology", "objects": {}}', "```")


@pytest.mark.parametrize(
    "code, expected",
    [
        ("x", ("```topojson", "x", "```")),
        ("a\nb", ("```topojson", "a", "b", "```")),
        ("a\n\nb", ("```topojson", "a", "", "b", "```")),
        # One trailing newline is not a line of code
        ("a\n", ("```topojson", "a", "```")),
        # Nothing inside is escaped
        ("# x *y* <b>", ("```topojson", "# x *y* <b>", "```")),
        # No code, no lines inside
        ("", ("```topojson", "```")),
        # The fence grows when the code holds a fence
        ("a\n```\nb", ("````topojson", "a", "```", "b", "````")),
    ],
)
def test_verify_the_fence_the_info_string_and_the_code_lines(code, expected) -> None:
    assert TOPOJSON(code).to_lines() == expected


def test_topojson_has_no_parameter_for_the_info_string() -> None:
    with pytest.raises(TypeError):
        TOPOJSON("x", "other")


@pytest.mark.parametrize("code", [42, 3.14, None, True, ["a"], b"bytes"])
def test_topojson_rejects_code_that_is_not_a_string(subtests, code) -> None:
    assert_exception_function(
        subtests,
        TOPOJSON,
        invalid_params=(code,),
        exception_type=ParamError,
        error_name="MARKDOWN_PARAM_INVALID_TYPE",
        value=code,
        verbose=False,
    )
