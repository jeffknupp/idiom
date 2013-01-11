import os.path
import fnmatch
import inspect
import importlib
import sys
import re

INDEX_RE = re.compile(r'``(.*?)``')
INDEX_SUB = r'\index{{{}}} `{}`'
DOCSTRING_SEPARATOR = '    \"\"\"\n'
DEFINE = 'def {name}():\n'
NO_CODE_FORMAT = """### {title}

{summary}

"""
FORMAT = """### {title}

{summary}

#### Harmful

~~~~{{.python}}
{harmful}
~~~~

#### Idiomatic

~~~~{{.python}}
{idiomatic}
~~~~

"""

PAGE_BREAK = """

\\newpage

"""

TITLE_BLOCK = """% Writing Idiomatic Python
% Jeff Knupp
% 2012

"""


def get_formatted_index_entry(match):
    matched_value = match.group(1)
    return INDEX_SUB.format(matched_value.replace('_', '\\_'), matched_value)

def strip_lines_from_test_function(lines, code_object):
    """Strip docstrings and test assertions from source"""

    # Begin after the function definition 'def ...'
    start = lines.index(DEFINE.format(name=code_object.__name__)) + 1
    if DOCSTRING_SEPARATOR in lines:
        index = lines.index(DOCSTRING_SEPARATOR, start) + 1
        start = lines.index(DOCSTRING_SEPARATOR, index) + 1

    # Strip out any assert_* lines, which are used for internal testing.
    return ''.join([line for line in lines[start:] if 'assert' not in line]).replace('##!', '')


def get_heading_prefix(path):
    """Return the Markdown header string based on the
    depth of the path. This allows nested topics to be
    properly added as subtopics of their parent.
    """
    return '#' * os.path.relpath(path).count('/')


def get_formatted_title(path):
    """Return the title of a new section given the path to the section"""
    filename = os.path.join(path, '__init__.py')
    title_heading_prefix = get_heading_prefix(filename)
    with open(filename, 'r') as init_file:
        init_documentation = init_file.read().replace('\"', '')
    return title_heading_prefix + init_documentation + '\n'


def get_relevant_code_lines(code_object):
    """Return the code of a code object stripped of commenting
    and documentation"""
    source_lines, _ = inspect.getsourcelines(code_object)
    return strip_lines_from_test_function(source_lines, code_object)


def get_formatted_idiom(filename):
    """Return the formatted text for a complete idiom given the path
    to the Python file in which it resides."""
    as_module_name = os.path.splitext(filename)[0].replace('/', '.')
    module = importlib.import_module(as_module_name)
    title, _, summary = inspect.getdoc(module).partition('\n')
    try:
        idiomatic = get_relevant_code_lines(module.test_idiomatic)
        harmful = get_relevant_code_lines(module.test_harmful)

        formatted_idiom = FORMAT.format(title=title, summary=summary, harmful=harmful, idiomatic=idiomatic)
    except AttributeError:
        formatted_idiom = NO_CODE_FORMAT.format(title=title, summary=summary)

    return re.sub(INDEX_RE, get_formatted_index_entry, formatted_idiom)
#    try:
#        for match in re.finditer(INDEX_RE, formatted_idiom):
#            escape_underscores = INDEX_SUB.format(match.group(0).replace('_', '\_'), match.group(0))
#            formatted_idiom = formatted_idiom[match.start(0):] + escape_underscores + formatted_idiom[:match.end(0)+1]
#    except TypeError:
#        pass
#    return formatted_idiom


def write_section(section_name, version, versioned_output_filename):
    """Append a complete idiom 'chapter' given a specific section
    name"""
    section_path = os.path.join(os.getcwd(), section_name)
    version_directory_name = version + 'only'
    with open(versioned_output_filename, 'a') as output_handle:

        for root, dirnames, filenames in os.walk(section_path):
            if '__pycache__' in root:
                continue
            if 'only' in root and os.path.split(root)[1] != version_directory_name:
                continue
            elif 'only' not in root:
                output_handle.write(get_formatted_title(root))
            for filename in fnmatch.filter(filenames, '[23a-z]*.py'):
                relative_path = os.path.join(os.path.relpath(root), filename)
                output_handle.write(get_formatted_idiom(relative_path) + PAGE_BREAK)

if __name__ == '__main__':
    section_order = ['control_structures',
                     'formatting',
                     'functions',
                     'managing_resources',
                     'recipes',
                     'organizing_your_code',
                     'working_with_data']

    version = sys.argv[1]
    output_file_name = sys.argv[2]
    versioned_output_filename = '{}_{}.md'.format(output_file_name, version)
    with open(versioned_output_filename, 'w') as file_handle:
        file_handle.write(TITLE_BLOCK)
    for section in section_order:
        write_section(section, version, versioned_output_filename)
