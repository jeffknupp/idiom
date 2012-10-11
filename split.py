import os.path
import os
import fnmatch
import os
import glob

files = list()
for root, dirnames, filenames in os.walk(os.getcwd()):
  for filename in fnmatch.filter(filenames, '*.md'):
      files.append(os.path.join(root, filename))

for filename in files:
    with open(filename, 'r') as file_handle:
        (_, _, rest) = file_handle.read().partition('####')
        (description, _, code) = rest.partition('####')
        (harmful, _, idiomatic) = code.partition('####')
    with open(filename, 'w') as file_handle:
        file_handle.write('####' + description)

    base = os.path.splitext(filename)[0]
    idiomatic_file = base + '_idiomatic.py'
    harmful_file = base + '_harmful.py'
    with open(idiomatic_file, 'w') as file_handle:
        file_handle.write(idiomatic)
    with open(harmful_file, 'w') as file_handle:
        file_handle.write(harmful)
