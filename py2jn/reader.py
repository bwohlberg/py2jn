"""Split a Python script into markdown and code sections."""

import io
import re
import tokenize


# Triple quoted string literal, optionally with a raw or unicode prefix
_MARKDOWN_RE = re.compile(r'[rRuU]?(\'\'\'|""")(.*)\1', re.DOTALL)

# Encoding declaration (see PEP 263)
_ENCODING_RE = re.compile(r'[ \t\f]*#.*?coding[:=][ \t]*[-\w.]+')

# Tokens that do not form part of a statement
_NON_STATEMENT = frozenset((tokenize.COMMENT, tokenize.NL, tokenize.INDENT,
                            tokenize.DEDENT))


def split_script(script):
    """
    Split a string containing a Python script into markdown and code
    sections. Each module-level statement consisting only of a triple
    quoted string literal is a markdown section, and everything between
    these is a code section. The text of both is copied from the script
    without interpreting any escape sequences.

    Returns a list of tuples of section type ('markdown' or 'code') and
    section text. Empty sections are omitted.
    """

    # Convert all line endings to '\n'
    script = io.StringIO(script, newline=None).read()
    lines = script.split('\n')

    # An encoding declaration is not meaningful in a notebook
    for n in range(min(2, len(lines))):
        if not lines[n].lstrip().startswith('#'):
            break
        if _ENCODING_RE.match(lines[n]):
            lines[n] = ''
            break

    sections = []
    codestart = 0
    for token in _markdown_tokens(script):
        # Line numbers in tokens start at 1
        start, end = token.start[0] - 1, token.end[0]
        sections.append(('code', _strip_blank_lines(lines[codestart:start])))
        text = _MARKDOWN_RE.fullmatch(token.string).group(2)
        sections.append(('markdown', text.strip()))
        codestart = end
    sections.append(('code', _strip_blank_lines(lines[codestart:])))

    return [(kind, text) for kind, text in sections if text]


def _markdown_tokens(script):
    """
    Generate the token of each string literal that represents a markdown
    section.
    """

    # Tokens, other than comments, in the current statement
    statement = []
    for token in tokenize.generate_tokens(io.StringIO(script).readline):
        if token.type == tokenize.NEWLINE:
            if len(statement) == 1:
                first = statement[0]
                if first.type == tokenize.STRING and first.start[1] == 0 \
                   and _MARKDOWN_RE.fullmatch(first.string):
                    yield first
            statement = []
        elif token.type not in _NON_STATEMENT:
            statement.append(token)


def _strip_blank_lines(lines):
    """Join lines after removing leading and trailing blank lines."""

    start, end = 0, len(lines)
    while start < end and not lines[start].strip():
        start += 1
    while end > start and not lines[end - 1].strip():
        end -= 1
    return '\n'.join(lines[start:end])
