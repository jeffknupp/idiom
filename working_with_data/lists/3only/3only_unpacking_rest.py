"""
Use the ``* operator`` to represent the "rest" of a list
Often times, especially when dealing with the arguments to functions, it's
useful to extract the first few elements of a list while keeping the "rest"
for use later. Python 2 has no easy way to accomplish this aside from using
slices as shown below. Python 3 allows you to use the ``* operator`` on the
left hand side of an assignment to represent the rest of a ``sequence``.
"""

def test_idiomatic():
    """
    >>> test_idiomatic()
    ['c', 'd', 'e']
    """
    some_list = ['a', 'b', 'c', 'd', 'e']
    (first, second, *rest) = some_list
    print (rest)


def test_harmful():
    """
    >>> test_harmful()
    ['c', 'd', 'e']
    """
    some_list = ['a', 'b', 'c', 'd', 'e']
    (first, second, rest) = some_list[0], some_list[1], some_list[2:]
    print (rest)
