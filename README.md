# py2jn

[![PyPi Release](https://badge.fury.io/py/py2jn.svg)](https://badge.fury.io/py/py2jn)
[![Supported Python Versions](https://img.shields.io/badge/python-3.11+-green.svg)](https://github.com/bwohlberg/py2jn)
[![Test Coverage](https://codecov.io/gh/bwohlberg/py2jn/graph/badge.svg)](https://codecov.io/gh/bwohlberg/py2jn)

py2jn is a utility for converting Python scripts into Jupyter Notebooks.  Module-level multiline (triple quote) string literals are converted into markdown cells, and sections of code separated by such strings are converted into distinct code cells.

Only strings that form a complete statement are converted, and the text is used exactly as it appears in the script, without interpreting any escape sequences. Raw strings (`r"""`) are also converted, but f-strings are not.


## Related Packages

This package is a fork of [sklam/py2nb](https://github.com/sklam/py2nb), which is no longer maintained. Of the numerous forks of this original project, the only ones that appear to include significant additional development are:
* [blueogive/py2nb](https://github.com/blueogive/py2nb)   Adds proper packaging including tests, and syntax for specifying raw notebook cells.
* [MarcusJones/py2jnb](https://github.com/MarcusJones/py2jnb)   Adds proper packaging including tests, and syntax for specifying notebook code cells. This package is available [via pip](https://pypi.org/project/py2jnb/).

There are also some independent packages with the same name and roughly the same
goals:
* [bjornaa/py2nb](https://github.com/bjornaa/py2nb)   Requires cell boundaries to be indicated via comments.
* [chicham/py2nb](https://github.com/chicham/py2nb)   Requires markdown, raw, and code cells to be indicated via comments.
* [williamjameshandley/py2nb](https://github.com/williamjameshandley/py2nb)   Requires markdown cells to be indicated via comments. This package is available [via pip](https://pypi.org/project/py2nb/).


## Requirements

The requirements are Python 3.11 or greater and [nbformat](https://github.com/jupyter/nbformat).


## Installation

To install the most recent release do
```bash
  pip install py2jn
```
To install from source, do the following in the package root directory
```bash
  pip install .
```


## Usage

### Command line

To convert a Python script into a Jupyter notebook do
```bash
  python -m py2jn input.py output.ipynb
```
To execute the notebook do
```bash
  jupyter nbconvert --to=notebook --execute output.ipynb
```
and to convert to HTML do
```bash
  jupyter nbconvert --to=html output.ipynb
```

### Python module

Module `py2jn` includes the following utility functions:

|Function                  |Description                                        |
|--------------------------|---------------------------------------------------|
|`py_string_to_notebook`   | Convert Python script in string to notebook object|
|`py_file_to_notebook`     | Convert Python script file to notebook object     |
|`write_notebook`          | Write notebook object to a file                   |
|`write_notebook_to_string`| Write notebook object to a string                 |
|`python_to_notebook`      | Convert Python script file to notebook file       |


## Examples

See files `example.py` and `example.ipynb` in the `tests` directory.


## Contact

Bug reports can be submitted via the [GitHub Issues interface](https://github.com/bwohlberg/py2jn/issues).


## License

py2jn is distributed as open-source software under a BSD 3-Clause License (see the ``LICENSE`` file for details).
