"""
####Avoid using a temporary variable when swapping two variables
There is no reason to swap using a temporary variable in Python. We can use tuples to make our intention more clear.
"""

def test_idiomatic():
(foo, bar) = (bar, foo)


def test_harmful():
temp = foo
foo = bar
bar = temp
