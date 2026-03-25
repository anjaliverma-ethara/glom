"""like jq, but with the full power of python in the spec.

Usage: python -m glom [FLAGS] [spec [target]]

Command-line interface to the glom library, providing nested data
access and data restructuring with the power of Python.


Flags:

  --help / -h                 show this help message and exit
  --target-file TARGET_FILE   path to target data source (optional)
  --target-format TARGET_FORMAT
                              format of the source data (json, python, toml,
                              or yaml) (defaults to 'json')
  --spec-file SPEC_FILE       path to glom spec definition (optional)
  --spec-format SPEC_FORMAT   format of the glom spec definition (json, python,
                              python-full) (defaults to 'python')
  --indent INDENT             number of spaces to indent the result, 0 to disable
                              pretty-printing (defaults to 2)
  --debug                     interactively debug any errors that come up
  --inspect                   interactively explore the data

try out:
`
curl -s https://api.github.com/repos/mahmoud/glom/events | python -m glom '[{"type": "type", "date": "created_at", "user": "actor.login"}]'

"""
import os
import ast
import sys
import json
from face import Command, Flag, face_middleware, PosArgSpec, PosArgDisplay, CommandLineError, UsageError
from face.utils import isatty
from boltons.iterutils import is_scalar
import glom
from glom import Path, GlomError, Inspect

def glom_cli(target, spec, indent, debug, inspect, scalar):
    """Command-line interface to the glom library, providing nested data
    access and data restructuring with the power of Python.
    """
    pass

def get_command():
    pass

def main(argv):
    pass

def console_main():
    pass

def mw_handle_target(target_text, target_format):
    """ Handles reading in a file specified in cli command.

    Args:
        target_text (str): The target data to load, as text
        target_format (str): Valid formats include `json`, `toml`, and `yml`/`yaml`
    Returns:
        The content of the file that you specified
    Raises:
        CommandLineError: Issue with file format or appropriate file reading package not installed.
    """
    pass

@face_middleware(provides=['spec', 'target'])
def mw_get_target(next_, posargs_, target_file, target_format, spec_file, spec_format):
    pass

def _from_glom_import_star():
    pass

def _eval_python_full_spec(py_text):
    pass

def _compile_code(code_str, name, env=None, verbose=False):
    pass