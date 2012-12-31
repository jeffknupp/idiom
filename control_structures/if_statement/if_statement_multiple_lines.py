"""
Avoid placing conditional branch on the same line as the colon
Using indentation to indicate scope (like you already do everywhere else in Python) makes it easy to determine what will be executed as part of a conditional statement.
"""

from nose.tools.trivial import assert_equals

def test_idiomatic():
    name = 'Jeff'
    address = 'New York, NY'
    output = ''

    if name:
        output += name + '\n'
    output += address

    assert_equals(output, 'Jeff\nNew York, NY')

def test_harmful():
    """
    >>> test_harmful()
    Jeff
    New York, NY
    """
    name = 'Jeff'
    address = 'New York, NY'
    output = ''

    if name: output += name + '\n'
    output += address

    assert_equals(output, 'Jeff\nNew York, NY')
