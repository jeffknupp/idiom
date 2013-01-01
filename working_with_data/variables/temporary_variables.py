"""
Avoid using a temporary variable when swapping two variables
There is no reason to swap using a temporary variable in Python. We can use tuples to make our intention more clear.
"""

from nose.tools.trivial import assert_equals

def test_idiomatic():
    foo = 'Foo'
    bar = 'Bar'
    (foo, bar) = (bar, foo)

    assert_equals((foo, bar), ('Bar', 'Foo'))

def test_harmful():
    foo = 'Foo'
    bar = 'Bar'
    temp = foo
    foo = bar
    bar = temp

    assert_equals((foo, bar), ('Bar', 'Foo'))
