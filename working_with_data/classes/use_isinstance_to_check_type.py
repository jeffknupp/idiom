"""
Use the ``isinstance`` function to determine the type of an object Many novices incorrectly believe that Python is "untyped." In fact, Python
*does* have types and, accordingly, type errors. Using ``'`` on 
an ``int`` and ``string``, for example, will result in a ``TypeError``. If
you're writing code that needs to work differently based on the type of
some variable, knowing how ``isinstance`` works will go a long way towards
helping you along.

``isinstance(object, class-or-object-or-tuple)`` is a built-in function that returns 
`True` if *object* is of the same type or subtype as the second argument. If the
second argument is a ``tuple``, the function returns `True` if the object is of
the same type or subtype as *any* of the elements of the ``tuple``. While you'll
most often see `isinstance` used to determine if a certain object is a built-in
type like ``list`` or ``dict``, remember that *any* class can be used as the
second argument, including user-defined types.

"""

def test_harmful():
    """
    >>> test_harmful()
    5
    5
    10
    """
    def get_size(some_object):
        """Return the "size" of *some_object*, where size = len(some_object) for
        sequences, size = some_object for integers and floats, and size = 1 for
        True, False, or None."""

        try:
            return len(some_object)
        except TypeError:
            if some_object in (True, False, type(None)):
                return 1
            else:
                return int(some_object)

    print(get_size('hello'))
    print(get_size([1, 2, 3, 4, 5]))
    print(get_size(10.0))

def test_idiomatic():
    """
    >>> test_harmful()
    5
    5
    10
    """
    def get_size(some_object):
        if isinstance(some_object, (list, dict, str, tuple)):
            return len(some_object)
        elif isinstance(some_object, (bool, type(None))):
            return 1
        elif isinstance(some_object, (int, float)):
            return int(some_object)

    print(get_size('hello'))
    print(get_size([1, 2, 3, 4, 5]))
    print(get_size(10.0))
