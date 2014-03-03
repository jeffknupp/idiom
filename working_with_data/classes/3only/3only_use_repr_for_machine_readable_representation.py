"""
Use `__repr__` for a machine-readable representation of a class
While `__str__` is used for printing a class in a way that a human can read,
`__repr__` is used for *machines* to read. Python's default implementation for
`__repr__` is useless, but it would be very difficult to come up with a globally
useful (and correct) version.
`__repr__` should contain all the information necessary to reconstruct the
object, and it should be possible to distinguish between two different instances
using `__repr__`. A good rule of thumb is, if possible, `eval(repr(instance))==instance`.
It's especially useful in logging, as elements of a list are printed using their
`__repr__` attribute rather than `__str__` (or else distinguishing between
*real* string objects and objects with a simple string representation would be
impossible).
"""

def test_harmful():
    """
    >>> test_harmful()
    [<3only_use_repr_for_machine_readable_representation.test_harmful.<locals>.Foo object at 0x...>, <3only_use_repr_for_machine_readable_representation.test_harmful.<locals>.Foo object at 0x...>]
    """
    class Foo():
        def __init__(self, bar=10, baz=12, cache=None):
            self.bar = bar
            self.baz = baz
            self._cache = cache or {}

        def __str__(self):
            return 'Bar is {}, Baz is {}'.format(self.bar, self.baz)

    def log_to_console(instance):
        print(instance)

    log_to_console([Foo(), Foo(cache={'x': 'y'})])

def test_idiomatic():
    """
    >>> test_idiomatic()
    [Foo(10, 12, {}), Foo(10, 12, {'x': 'y'})]
    """
    class Foo():
        def __init__(self, bar=10, baz=12, cache=None):
            self.bar = bar
            self.baz = baz
            self._cache = cache or {}

        def __str__(self):
            return '{}, {}'.format(self.bar, self.baz)

        def __repr__(self):
            return 'Foo({}, {}, {})'.format(self.bar, self.baz, self._cache)
    
    def log_to_console(instance):
        print(instance)

    log_to_console([Foo(), Foo(cache={'x': 'y'})])
