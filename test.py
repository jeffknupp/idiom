import os.path
import os
import fnmatch
import collections

directories = collections.defaultdict(list)

for root, dirnames, filenames in os.walk(os.getcwd()):
    for filename in fnmatch.filter(filenames, '*.py'):
        full_path = os.path.join(root, filename)
        directories[os.path.dirname(full_path)].append(os.path.basename(full_path))

for directory, files in directories.items():
    test_file_name = 'test_' + os.path.basename(directory) + '.py'
    with open(os.path.join(directory, test_file_name), 'w') as test_handle:
        for filename in files:
            file_module_name = os.path.splitext(filename)[0]
            test_handle.write('from {} import *\n'.format(file_module_name))
