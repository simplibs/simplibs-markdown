from .AUTOLINK_ADDRESS import AUTOLINK_ADDRESS


_DESIGN_NOTES = """
# Markdown Inline Helpers Sub-Package

## Purpose
Private constants of the inline nodes. 

## Internal Components Registry

| Component               | Type     | Description                                                   |
| :---------------------- | :------- | :------------------------------------------------------------ |
| `ALWAYS_ESCAPED`        | Constant | Characters escaped everywhere in text.                        |
| `AUTOLINK_ADDRESS`      | Constant | What an autolink may hold: a URI with a scheme or an e-mail.  |
| `EMPHASIS_REPEAT`       | Constant | How many times each emphasis kind repeats its marker.         |
| `LINE_BREAKS`           | Constant | The text of each line break style.                            |
| `LINE_START_ESCAPED`    | Constant | Characters escaped only at the start of a line.               |
| `REFERENCE_FORMS`       | Constant | Pattern, template and description of each reference kind.     |
"""