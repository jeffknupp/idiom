import os.path
import fnmatch
import collections
import inspect
import importlib
import sys


FORMAT = """{heading}{title}
{summary}

{small_heading} Harmful

~~~~{.python}
{harmful}
~~~~

{small_heading} Idiomatic

~~~~{.python}
{idiomatic}
~~~~

"""

if __name__ == '__main__':
    output_file_name = sys.argv[1]
    modules = list()
    for root, dirnames, filenames in os.walk(os.getcwd()):
        for filename in fnmatch.filter(filenames, '*.py'):
            if filename not in ('__init__.py', 'generate.py'):
                full_path = os.path.join(root, filename)
                module_name = os.path.splitext(filename)[0].replace('/', '.')
                depth = 1 + os.path.relpath(root).count('/')
                modules.append((importlib.machinery.SourceFileLoader(module_name, full_path).load_module(module_name), depth))

    with open(output_file_name, 'w') as output_handle:
        for module, depth in modules:
            print (depth)
            summary = inspect.getdoc(module)
            idiomatic = ''.join(inspect.getsourcelines(module.test_idiomatic)[0])
            harmful = ''.join(inspect.getsourcelines(module.test_harmful)[0])
