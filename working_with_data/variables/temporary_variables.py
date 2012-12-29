"""
Avoid using a temporary variable when swapping two variables
There is no reason to swap using a temporary variable in Python. We can use tuples to make our intention more clear.
"""
def test_idiomatic():
    """
    >>> test_idiomatic()
    Bar
    Foo
    """
    foo = 'Foo'
    bar = 'Bar'
    (foo, bar) = (bar, foo)
    print (foo)
    print (bar)


def test_harmful():
    """
    >>> test_harmful()
    Bar
    Foo
    """
    foo = 'Foo'
    bar = 'Bar'
    temp = foo
    foo = bar
    bar = temp
    print (foo)
    print (bar)
