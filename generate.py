import os.path
import fnmatch
import inspect
import importlib
import sys

DOCSTRING_SEPARATOR = '    \"\"\"\n'
DEFINE = 'def {name}():\n'
FORMAT = """#### {title}

{summary}

###### Harmful

~~~~{{.python}}
{harmful}
~~~~

###### Idiomatic

~~~~{{.python}}
{idiomatic}
~~~~

"""


def strip_lines_from_test_function(lines, code_object):
    """Strip docstrings and test assertions from source"""

    start = lines.index(DEFINE.format(name=code_object.__name__)) + 1
    if DOCSTRING_SEPARATOR in lines:
        index = lines.index(DOCSTRING_SEPARATOR, start) + 1
        start = lines.index(DOCSTRING_SEPARATOR, index) + 1

    return ''.join([line for line in lines[start:] if 'assert' not in line])



def get_heading_prefix(path):
    return '#' * os.path.relpath(path).count('/')


def should_include_line_break(path):
    return os.path.relpath(path).count('/') <= 1


def write_title(filename, output_handle):
    title_heading_prefix = get_heading_prefix(filename)
    with open(filename, 'r') as init_file:
        init_documentation = init_file.read().replace('\"', '')
    output_handle.write(title_heading_prefix + init_documentation + '\n')


def get_relevant_code_lines(code_object):
    source_lines, _ = inspect.getsourcelines(code_object)
    return strip_lines_from_test_function(source_lines, code_object)


def write_idiom(output_handle, filename):
    as_module_name = os.path.splitext(filename)[0].replace('/', '.')
    module = importlib.machinery.SourceFileLoader(
        as_module_name, filename).load_module(as_module_name)
    title, _, summary = inspect.getdoc(module).partition('\n')
    idiomatic = get_relevant_code_lines(module.test_idiomatic)
    harmful = get_relevant_code_lines(module.test_harmful)

    output_handle.write(FORMAT.format( title=title,
        summary=summary, harmful=harmful, idiomatic=idiomatic))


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
