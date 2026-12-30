from enum import Enum


class FootnoteRole(Enum):
    """The part of a footnote that a node represents."""

    REFERENCE = "reference"
    DEFINITION = "definition"


_DESIGN_NOTES = """
# FootnoteRole — The Marker and the Note

## Purpose
The allowed values of one switch of a node, so that a wrong value is refused
by its type instead of being written out.

## Members
* `REFERENCE` — `[^1]`, the marker inside a line of text (an inline node).
* `DEFINITION` — `[^1]: text`, the note itself (a block node).

## Why a Role Instead of Two Nodes
One label ties both together. The cost is that `Footnote.node_level` depends
on the role.
"""
