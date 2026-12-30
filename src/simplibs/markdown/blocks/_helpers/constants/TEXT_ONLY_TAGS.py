from typing import Final


TEXT_ONLY_TAGS: Final[frozenset[str]] = frozenset({
    "h1", "h2", "h3", "h4", "h5", "h6", "p", "pre", "script", "style", "summary", "textarea",
})
"""Raw tags that cannot hold Markdown blocks either."""


_DESIGN_NOTES = """
# TEXT_ONLY_TAGS — Tags for Text

## Purpose
`Html` refuses Markdown formatting in these.
"""
