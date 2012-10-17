import os.path
import os
import fnmatch
import collections

directories = collections.defaultdict(list)

for root, dirnames, filenames in os.walk(os.getcwd()):
    for filename in fnmatch.filter(filenames, '*.md'):
        full_path = os.path.join(root, filename)
        directories[os.path.dirname(full_path)].append(os.path.basename(full_path))

for directory, files in directories.items():
    for filename in files:
        file_base_name = os.path.splitext(filename)[0]
        result_file = os.path.join(directory, file_base_name + '.py')
        idiomatic = os.path.join(directory, file_base_name + '_idiomatic.py')
        harmful = os.path.join(directory, file_base_name + '_harmful.py')
        markdown = os.path.join(directory, filename)
        with open(os.path.join(directory, result_file), 'w') as result_handle:
            result_handle.write('"""\n')
            result_handle.write(open(markdown).read())
            result_handle.write('"""')
            result_handle.write('\n\ndef test_idiomatic():\n')
            result_handle.write(open(idiomatic).read())
            result_handle.write('\n\ndef test_harmful():\n')
            result_handle.write(open(harmful).read())
