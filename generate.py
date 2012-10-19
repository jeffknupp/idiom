import os.path
import fnmatch
import collections
import inspect
import importlib
import sys


DOCSTRING_SEPARATOR = '    \"\"\"\n'
FORMAT = """{heading}{title}
{summary}

{small_heading} Harmful

~~~~{{.python}}
{harmful}
~~~~

{small_heading} Idiomatic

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

if __name__ == '__main__':
    section_order = [ 'control_structures', 'formatting', 'functions', 'managing_resources',
            'recipes', 'script_writing', 'working_with_data']
    output_file_name = sys.argv[1]
    modules = list()
    for section in section_order:
        for root, dirnames, filenames in os.walk(os.path.join(os.getcwd(), section)):
            for filename in fnmatch.filter(filenames, '*.py'):
                if filename != 'generate.py':
                    full_path = os.path.join(root, filename)
                    module_name = os.path.splitext(filename)[0].replace('/', '.')
                    depth = 1 + os.path.relpath(root).count('/')
                    modules.append((importlib.machinery.SourceFileLoader(module_name, full_path).load_module(module_name), depth))

    with open(output_file_name, 'w') as output_handle:
        for module, heading in modules:
            small_heading = '#' * (heading + 1)
            heading = '#' * heading
            filename = os.path.basename(inspect.getsourcefile(module))
            if filename == '__init__.py':
                output_handle.write('#' * (heading - 1) + inspect.getdoc(module))
                continue
            title, *summary = inspect.getdoc(module).split('\n')
            idiomatic = strip_lines_from_test_function(inspect.getsourcelines(module.test_idiomatic)[0])
            harmful = strip_lines_from_test_function(inspect.getsourcelines(module.test_harmful)[0])

            output_handle.write(FORMAT.format(
                heading=heading, title=title,
                summary=''.join(summary), small_heading=small_heading,
                harmful=harmful, idiomatic=idiomatic))
