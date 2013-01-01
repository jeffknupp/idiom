import sys
import os

collect_ignore = ['setup.py']

version = sys.version_info[0]
print version

sections = ['control_structures',
                     'formatting',
                     'functions',
                     'managing_resources',
                     'recipes',
                     'script_writing',
                     'working_with_data']

for section_path in sections:
    for root, dirnames, filenames in os.walk(section_path):
        for file_name in filenames:
            if file_name == '__init__.py':
                print 'ignoring {}'.format(os.path.join(root, file_name))
                collect_ignore.append(os.path.join(root, file_name))
            elif 'only' in file_name and not file_name.startswith(str(version)):
                print 'ignoring {}'.format(os.path.join(root, file_name))
                collect_ignore.append(os.path.join(root, file_name))
