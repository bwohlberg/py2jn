"""Command line interface."""

import argparse

from py2jn.tools import python_to_notebook


def main():
    ap = argparse.ArgumentParser(
        prog='python -m py2jn',
        description='Convert a literate Python script into a Jupyter Notebook')
    ap.add_argument('source', help='python filename')
    ap.add_argument('destination', help='output notebook filename')
    args = ap.parse_args()
    python_to_notebook(input_filename=args.source,
                       output_filename=args.destination)


if __name__ == '__main__':
    main()
