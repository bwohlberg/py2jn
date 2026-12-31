# Release Notes

## Version 0.0.4 (not yet released)

- No changes yet


## Version 0.0.3 (2026-12-31)

- Python 3.11 or greater is now required
- Code is now copied unchanged from the script. Previously, some code was lost
  or modified, including triple quoted strings at the start of a line within a
  statement, and form feeds or whitespace-only lines within strings.
- Raw triple quoted strings are now converted to markdown cells
- Quotes at the start or end of markdown text are no longer removed
- Encoding declarations in script files are now respected
- Converting a script always gives the same notebook, instead of one with
  random cell ids
- Notebook objects now have format version 4 by default, instead of 3
- Replaced the functions in `py2jn.reader` with `split_script`


## Version 0.0.2 (2018-12-31)

- Bug fix: function missing from `tools.__all__`


## Version 0.0.1 (2018-12-22)

- Initial release
