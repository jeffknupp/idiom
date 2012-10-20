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
    with open(output_file_name, 'w') as output_handle:
        for section in section_order:
            for root, dirnames, filenames in os.walk(os.path.join(os.getcwd(), section)):
                for filename in fnmatch.filter(filenames, '*.py'):
                    depth = 3 + os.path.relpath(root).count('/')
                    if filename == '__init__.py':
                        with open(os.path.join(root, filename), 'r') as init_file:
                            init_documentation = init_file.read()
                        output_handle.write('#' * (depth - 1) + init_documentation.replace('\"', ''))
                    if filename not in ('__init__.py', 'generate.py'):
                        full_path = os.path.join(root, filename)
                        relpath = os.path.relpath(root)
                        module_name = os.path.splitext(filename)[0].replace('/', '.')
                        depth = 3 + os.path.relpath(root).count('/')
                        module = importlib.machinery.SourceFileLoader(module_name, full_path).load_module(module_name)
                        small_heading = '#' * (depth + 1)
                        heading = '#' * depth
                        title, *summary = inspect.getdoc(module).split('\n')
                        idiomatic = strip_lines_from_test_function(inspect.getsourcelines(module.test_idiomatic)[0])
                        harmful = strip_lines_from_test_function(inspect.getsourcelines(module.test_harmful)[0])

                        output_handle.write(FORMAT.format(
                        heading=heading, title=title,
                        summary='\n'.join(summary), small_heading=small_heading,
                        harmful=harmful, idiomatic=idiomatic))

#    with open(output_file_name, 'w') as output_handle:
#        for module, depth, full_path in modules:
#           for base_module_path in os.path.split(full_path)[0].split('/'):
#                print (base_module_path)
#                if base_module_path not in seen_modules:
#                    with open(os.path.join(base_module_path, '__init__.py'), 'r') as init_file:
#                        init_documentation = init_file.read()
#                    output_handle.write('#' * (depth - 1) + init_documentation.replace('\"', ''))
#                    seen_modules.append(base_module_path)
