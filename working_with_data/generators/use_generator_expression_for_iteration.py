"""
Prefer a generator expression to a list comprehension for simple iteration

When dealing with sequences, it is common to need to iterate over a slightly modified version of the sequence
a single time. For example, you may want to print out the first names of all of your users in all capital letters.
Your first instinct should be to build and iterate over the sequence in place. List comprehensions seem like the ideal
tool for the job, but there's an even better Python builtin: a generator expression.

The main difference? A list comprehension
generates a list object and fills in all of the elements immediately. For large lists, this can be prohibitively costly. The
generator returned by a generator expression, on the other hand, generates each element "on-demand". That list of upper case 
user names you want to print out?  Probably not a problem. But what if you wanted to write out the title of every book known 
to the Library of Congress? You'd likely run out of memory in generating your list comprehension, while a generator 
expression won't bat an eyelash.  A logical extension of the way generator expressions 
work is that you can use a them on infinite sequences.
"""

from nose.tools.trivial import assert_equals
from nose.tools import with_setup


def setup():
    global NAMES
    NAMES = list()


def get_all_usernames():
    return ('Larry', 'Moe', 'Curly')


def process_normalized_username(name):
    NAMES.append(name)


@with_setup(setup)
def test_harmful():

    for uppercase_name in [name.upper() for name in get_all_usernames()]:
        process_normalized_username(uppercase_name)


    assert_equals(NAMES, ['LARRY', 'MOE', 'CURLY'])

@with_setup(setup)
def test_idiomatic():

    for uppercase_name in (name.upper() for name in get_all_usernames()):
        process_normalized_username(uppercase_name)

    assert_equals(NAMES, ['LARRY', 'MOE', 'CURLY'])
