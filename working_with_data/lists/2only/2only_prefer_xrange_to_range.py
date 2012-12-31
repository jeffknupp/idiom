"""
Prefer `xrange` to `range` unless you need the resulting list

Both `xrange` and `range` let you iterate over a list of numbers in a specified range. `xrange`, however,
doesn't store the entire list in memory. Much of the time this isn't an issue. If you're working with very
large number ranges (or breaking out of a loop over a very large range), the memory and performance gains
can be substantial.
"""

from nose.tools.trivial import assert_equals

def test_harmful():

    # A loop over a large range that breaks out early: a double whammy!
    even_number = int()
    for index in range (1000000):
        if index % 2 == 0:
            even_number = index
            break

    assert_equals(even_number, 0)

def test_idiomatic():
    even_number = int()
    for index in xrange(1000000):
        if index % 2 == 0:
            even_number = index
            break

    assert_equals(even_number, 0)
