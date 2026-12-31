"""Utility functions."""

import tokenize

import nbformat
from nbformat import v4

from .reader import split_script


__all__ = ['py_string_to_notebook', 'py_file_to_notebook',
           'write_notebook', 'write_notebook_to_string',
           'python_to_notebook']


def py_string_to_notebook(str, nbver=None):
    """
    Convert a string representation of a regular Python script into
    a notebook object. The major version of the notebook format is
    `nbver`, or 4 if not specified.
    """

    new_cell = {'code': v4.new_code_cell, 'markdown': v4.new_markdown_cell}
    # Cell ids are random by default. Assign them in sequence so that a
    # script is always converted to the same notebook.
    cells = [new_cell[kind](text, id=f'cell-{n}')
             for n, (kind, text) in enumerate(split_script(str), start=1)]
    nb = v4.new_notebook(cells=cells)

    if nbver is not None:
        nb = nbformat.convert(nb, nbver)
    return nb


def py_file_to_notebook(filename, nbver=None):
    """
    Convert a Python file into a notebook object. The major version of the
    notebook format is `nbver`, or 4 if not specified.
    """

    # Respects any encoding declaration in the file
    with tokenize.open(filename) as fin:
        return py_string_to_notebook(fin.read(), nbver=nbver)


def write_notebook(nb, filename, nbver=nbformat.current_nbformat):
    """
    Write a notebook object to a file. Use the most recent version of
    nbformat by default.
    """

    with open(filename, 'w', encoding='utf-8') as fout:
        nbformat.write(nb, fout, version=nbver)


def write_notebook_to_string(nb, nbver=nbformat.current_nbformat):
    """
    Write a notebook object to a string. Use the most recent version of
    nbformat by default.
    """

    # Notebook files end with a newline
    return nbformat.writes(nb, version=nbver).rstrip('\n') + '\n'


def python_to_notebook(input_filename, output_filename):
    """
    Convert the given python source file into a properly formatted
    notebook.
    """

    nb = py_file_to_notebook(input_filename)
    write_notebook(nb, output_filename)
