class SimplibsMarkdownError(Exception):
    """The mark of `simplibs-markdown`: every error card of this library inherits it.

    Use it to catch what the library itself refuses:

        try:
            Heading("Title", level=7)
        except SimplibsMarkdownError:
            ...
    """


_DESIGN_NOTES = """
# SimplibsMarkdownError — The Mark of the Library

## Purpose
One `except` for every card of this library. It inherits only from `Exception`
and holds nothing, so it says where an error comes from, not what it is.

## Where It Does Not Reach
Writing a file raises the errors of `simplibs-file`, which carry no mark.
"""
