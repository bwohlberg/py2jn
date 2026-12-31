"""Tests for py2jn package"""

import os
import subprocess
import sys
from pathlib import Path

import nbformat
import pytest

import py2jn
from py2jn.__main__ import main
from py2jn.reader import split_script


SCRIPT = Path(__file__).parent / 'example.py'
NOTEBOOK = Path(__file__).parent / 'example.ipynb'


def read(path):
    return path.read_text(encoding='utf-8')


def test_file_to_file(tmp_path):
    out = tmp_path / 'example.ipynb'
    py2jn.python_to_notebook(SCRIPT, out)
    assert read(out) == read(NOTEBOOK)


def test_string_to_string():
    nb = py2jn.py_string_to_notebook(read(SCRIPT))
    assert py2jn.write_notebook_to_string(nb) == read(NOTEBOOK)


def test_main(tmp_path, monkeypatch):
    out = tmp_path / 'example.ipynb'
    monkeypatch.setattr(sys, 'argv', ['py2jn', str(SCRIPT), str(out)])
    main()
    assert read(out) == read(NOTEBOOK)


def test_module_command(tmp_path):
    out = tmp_path / 'example.ipynb'
    env = dict(os.environ, PYTHONPATH=str(Path(py2jn.__file__).parents[1]))
    subprocess.run([sys.executable, '-m', 'py2jn', SCRIPT, out], check=True,
                   env=env)
    assert read(out) == read(NOTEBOOK)


def test_code_runs():
    nb = nbformat.read(NOTEBOOK, as_version=4)
    code = '\n'.join(c.source for c in nb.cells if c.cell_type == 'code')
    exec(compile(code, 'example', 'exec'), {'__name__': 'test'})


def test_versions():
    script = '"""text"""\nx = 1\n'
    nb = py2jn.py_string_to_notebook(script)
    nbformat.validate(nb)
    assert nb.nbformat == 4
    assert py2jn.py_string_to_notebook(script, nbver=4) == nb
    nb3 = py2jn.py_string_to_notebook(script, nbver=3)
    assert nb3.nbformat == 3
    assert nb3.worksheets[0].cells[1].input == 'x = 1'
    out = py2jn.write_notebook_to_string(nb, nbver=3)
    assert nbformat.reads(out, as_version=nbformat.NO_CONVERT).nbformat == 3


@pytest.mark.parametrize('encoding', ['utf-8', 'utf-8-sig', 'latin-1'])
def test_encoding(tmp_path, encoding):
    script, out = tmp_path / 'script.py', tmp_path / 'out.ipynb'
    decl = encoding.removesuffix('-sig')
    script.write_text(f'#!/usr/bin/env python\n# -*- coding: {decl} -*-\n'
                      '"""é"""\nx = "ü"\n', encoding=encoding)
    py2jn.python_to_notebook(script, out)
    cells = nbformat.read(out, as_version=4).cells
    assert [c.source for c in cells] == ['#!/usr/bin/env python', 'é',
                                         'x = "ü"']


@pytest.mark.parametrize('script, markdown', [
    ('"""text"""', 'text'),
    ("'''text'''\n", 'text'),
    ('"""\n# A\n\n* b\n  * c\n"""\n', '# A\n\n* b\n  * c'),
    ('r"""\n$\\alpha$\n"""\n', '$\\alpha$'),
    ('"""\n$\\beta$ \\n\n"""\n', '$\\beta$ \\n'),
    ('"""\n"a" and "b"\n"""\n', '"a" and "b"'),
    ('"""text"""  # comment\n', 'text'),
    ('"""\r\na\r\nb\r\n"""\r\n', 'a\nb'),
])
def test_markdown(script, markdown):
    assert split_script(script) == [('markdown', markdown)]


@pytest.mark.parametrize('code', [
    '"text"',
    'f"""\n{a}\n"""',
    'b"""text"""',
    'x = f(\n"""\ntext\n""")',
    '"""a {}""".format(1)',
    '"""a"""; x = 1',
    '"""a""" """b"""',
    'x = """a\n   \nb"""',
    'x = "a\x0cb"',
    'x = 1 +\\\n    2',
    'def f():\n    """text"""\n\n\n    return 1',
    'if x:\n\ty = 1  \n\tz = 2',
    '%matplotlib inline\n!ls -l\nx = 1',
    'x = 1\n# <markdowncell>\n# text\ny = 2',
    'x = 1\n# coding: utf-8',
])
def test_code_unchanged(code):
    assert split_script(f'\n\n{code}\n\n') == [('code', code)]


def test_sections():
    assert split_script('') == []
    assert split_script('""""""\n\n') == []
    script = '# a\n\n"""b"""\n"""c"""\n\n\nx = 1\n\n\n"""d"""\n# e'
    assert split_script(script) == [
        ('code', '# a'), ('markdown', 'b'), ('markdown', 'c'),
        ('code', 'x = 1'), ('markdown', 'd'), ('code', '# e')]


def test_encoding_declaration():
    # Only a declaration in the first two lines is valid
    assert split_script('# a\n# coding: utf-8\n# b') == [('code', '# a\n\n# b')]
    script = '# a\n# b\n# coding: utf-8'
    assert split_script(script) == [('code', script)]
