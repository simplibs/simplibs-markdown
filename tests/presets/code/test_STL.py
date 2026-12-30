import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.markdown.base_class.enums import NodeLevel
from simplibs.markdown.blocks.CodeBlock import CodeBlock
from simplibs.markdown.blocks.enums import FenceChar
from simplibs.markdown.presets.code import STL


def test_stl_builds_a_fenced_code_block_with_this_info() -> None:
    node = STL("x")

    assert isinstance(node, CodeBlock)
    assert node.info == "stl"
    assert node.fence is FenceChar.BACKTICK
    assert node.indented is False
    assert node.node_level is NodeLevel.BLOCK


def test_stl_example_from_the_docstring() -> None:
    assert STL("solid cube\nendsolid cube").to_lines() == ("```stl", "solid cube", "endsolid cube", "```")


@pytest.mark.parametrize(
    "code, expected",
    [
        ("x", ("```stl", "x", "```")),
        ("a\nb", ("```stl", "a", "b", "```")),
        ("a\n\nb", ("```stl", "a", "", "b", "```")),
        # One trailing newline is not a line of code
        ("a\n", ("```stl", "a", "```")),
        # Nothing inside is escaped
        ("# x *y* <b>", ("```stl", "# x *y* <b>", "```")),
        # No code, no lines inside
        ("", ("```stl", "```")),
        # The fence grows when the code holds a fence
        ("a\n```\nb", ("````stl", "a", "```", "b", "````")),
    ],
)
def test_verify_the_fence_the_info_string_and_the_code_lines(code, expected) -> None:
    assert STL(code).to_lines() == expected


def test_stl_has_no_parameter_for_the_info_string() -> None:
    with pytest.raises(TypeError):
        STL("x", "other")


@pytest.mark.parametrize("code", [42, 3.14, None, True, ["a"], b"bytes"])
def test_stl_rejects_code_that_is_not_a_string(subtests, code) -> None:
    assert_exception_function(
        subtests,
        STL,
        invalid_params=(code,),
        exception_type=ParamError,
        error_name="MARKDOWN_PARAM_INVALID_TYPE",
        value=code,
        verbose=False,
    )
