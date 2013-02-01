"""
Use the ``* operator`` to represent the "rest" of a list
Often times, especially when dealing with the arguments to functions, it's
useful to extract a few elements at the beginning (or end) of a list while keeping the "rest"
for use later. Python 2 has no easy way to accomplish this aside from using
slices as shown below. Python 3 allows you to use the ``* operator`` on the
left hand side of an assignment to represent the rest of a ``sequence``.
"""

def test_idiomatic():
    """
    >>> test_idiomatic()
    ['c', 'd', 'e']
    ['b', 'c', 'd']
    ['a', 'b', 'c']
    """
    some_list = ['a', 'b', 'c', 'd', 'e']
    (first, second, *rest) = some_list
    print(rest)
    (first, *middle, last) = some_list
    print(middle)
    (*head, penultimate, last) = some_list
    print(head)


def test_harmful():
    """
    >>> test_harmful()
    ['c', 'd', 'e']
    ['b', 'c', 'd']
    ['a', 'b', 'c']
    """
    some_list = ['a', 'b', 'c', 'd', 'e']
    (first, second, rest) = some_list[0], some_list[1], some_list[2:]
    print(rest)
    (first, middle, last) = some_list[0], some_list[1:-1], some_list[-1]
    print(middle)
    (head, penultimate, last) = some_list[:-2], some_list[-2], some_list[-1]
    print(head)
