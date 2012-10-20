import os.path
import fnmatch
import collections
import inspect
import importlib
import sys


DOCSTRING_SEPARATOR = '    \"\"\"\n'
FORMAT = """{idiom_heading}{title}
{summary}

{code_heading} Harmful

~~~~{{.python}}
{harmful}
~~~~

{code_heading} Idiomatic

~~~~{{.python}}
{idiomatic}
~~~~

"""


def strip_lines_from_test_function(lines):
    # skip 'def test_...'
    start = 1

    if lines[1] == DOCSTRING_SEPARATOR:
        start = lines.index(DOCSTRING_SEPARATOR, 2) + 1

    return ''.join(lines[start:])


def get_heading_prefix(path, importance=0):
    default_heading_level = 3 + os.path.relpath(path).count('/')
    return '#' * (default_heading_level - importance)


def write_title(filename, output_handle):
    title_heading_prefix = get_heading_prefix(filename, importance=1)
    with open(filename, 'r') as init_file:
        init_documentation = init_file.read().replace('\"', '')
    output_handle.write(title_heading_prefix + init_documentation)


def get_relevant_code_lines(code_object):
    source_lines, _ = inspect.getsourcelines(code_object)
    return strip_lines_from_test_function(source_lines)


def write_idiom(output_handle, filename):
    as_module_name = os.path.splitext(filename)[0].replace('/', '.')
    module = importlib.machinery.SourceFileLoader(
        as_module_name, filename).load_module(as_module_name)
    idiom_heading = get_heading_prefix(filename)
    code_heading = get_heading_prefix(filename, importance=-1)
    title, _, summary = inspect.getdoc(module).partition('\n')
    idiomatic = get_relevant_code_lines(module.test_idiomatic)
    harmful = get_relevant_code_lines(module.test_harmful)

    output_handle.write(FORMAT.format(
        idiom_heading=idiom_heading, title=title,
        summary=summary, code_heading=code_heading,
        harmful=harmful, idiomatic=idiomatic))


def write_section(section_name):
    section_path = os.path.join(os.getcwd(), section_name)
    for root, dirnames, filenames in os.walk(section_path):
        for filename in fnmatch.filter(filenames, '*.py'):
            full_path = os.path.join(root, filename)
            if filename == '__init__.py':
                write_title(full_path, output_handle)
            else:
                write_idiom(output_handle, full_path)

if __name__ == '__main__':
    section_order = ['control_structures',
                     'formatting',
                     'functions',
                     'managing_resources',
                     'recipes',
                     'script_writing',
                     'working_with_data']

    output_file_name = sys.argv[1]
    with open(output_file_name, 'w') as output_handle:
        for section in section_order:
            write_section(section)
