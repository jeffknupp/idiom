"""
Avoid using a temporary variable when performing a ``swap`` of two values
There is no reason to ``swap`` using a temporary variable in Python. We can
use tuples to make our intention more clear.
"""

def test_idiomatic():
    foo = 'Foo'
    bar = 'Bar'
    (foo, bar) = (bar, foo)

    assert (foo, bar) == ('Bar', 'Foo')

def test_harmful():
    foo = 'Foo'
    bar = 'Bar'
    temp = foo
    foo = bar
    bar = temp

    assert (foo, bar) == ('Bar', 'Foo')
