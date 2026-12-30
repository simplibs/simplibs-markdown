import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.markdown.base_class.enums import NodeLevel
from simplibs.markdown.blocks.CodeBlock import CodeBlock
from simplibs.markdown.blocks.enums import FenceChar
from simplibs.markdown.presets.code import MERMAID


def test_mermaid_builds_a_fenced_code_block_with_this_info() -> None:
    node = MERMAID("x")

    assert isinstance(node, CodeBlock)
    assert node.info == "mermaid"
    assert node.fence is FenceChar.BACKTICK
    assert node.indented is False
    assert node.node_level is NodeLevel.BLOCK


def test_mermaid_example_from_the_docstring() -> None:
    assert MERMAID("graph TD; A-->B").to_lines() == ("```mermaid", "graph TD; A-->B", "```")


@pytest.mark.parametrize(
    "code, expected",
    [
        ("x", ("```mermaid", "x", "```")),
        ("a\nb", ("```mermaid", "a", "b", "```")),
        ("a\n\nb", ("```mermaid", "a", "", "b", "```")),
        # One trailing newline is not a line of code
        ("a\n", ("```mermaid", "a", "```")),
        # Nothing inside is escaped
        ("# x *y* <b>", ("```mermaid", "# x *y* <b>", "```")),
        # No code, no lines inside
        ("", ("```mermaid", "```")),
        # The fence grows when the code holds a fence
        ("a\n```\nb", ("````mermaid", "a", "```", "b", "````")),
    ],
)
def test_verify_the_fence_the_info_string_and_the_code_lines(code, expected) -> None:
    assert MERMAID(code).to_lines() == expected


def test_mermaid_has_no_parameter_for_the_info_string() -> None:
    with pytest.raises(TypeError):
        MERMAID("x", "other")


@pytest.mark.parametrize("code", [42, 3.14, None, True, ["a"], b"bytes"])
def test_mermaid_rejects_code_that_is_not_a_string(subtests, code) -> None:
    assert_exception_function(
        subtests,
        MERMAID,
        invalid_params=(code,),
        exception_type=ParamError,
        error_name="MARKDOWN_PARAM_INVALID_TYPE",
        value=code,
        verbose=False,
    )
