"""
Prepend "at risk" class attributes with a double underscore

Since all attributes in Python are essentially both "public" and "virtual", a subclass may unwittingly change an attribute of
the base class. In order to avoid name collisions when a class is meant to be inherited from, prepend "private" attributes with
a double underscore.

This parallels the idiom regarding single underscores (TODO: link): it is a bit more than mere convention. Prepending two underscores to an attribute name invokes Python's *name mangling*. If ```Foo``` is a class,  the definintion ```def __bar()``` will be 'mangled' to _Foo__bar. This makes it far less likely a subclass will inadvertently replace one of your class's attributes.

The example code below is taken straight from the Python tutorial, available at **PYTHON VERSION SENSITIVE LINK HERE**.
"""

from nose.tools.trivial import assert_raises, assert_equals

def test_harmful():

    class Mapping:
        def __init__(self, iterable):
            self.items_list = []
            self.update(iterable)

        def update(self, iterable):
            for item in iterable:
                self.items_list.append(item)

    class MappingSubclass(Mapping):

        def update(self, keys, values):
            # provides new signature for update()
            for item in zip(keys, values):
                self.items_list.append(item)

    with assert_raises(TypeError):
        mapping = MappingSubclass([0, 1, 2])

def test_idiomatic():

    class Mapping:
        def __init__(self, iterable):
            self.items_list = []
            self.__update(iterable)

        def update(self, iterable):
            for item in iterable:
                self.items_list.append(item)

        __update = update   # private copy of original update() method

    class MappingSubclass(Mapping):

        def update(self, keys, values):
            # provides new signature for update()
            # but does not break __init__()
            for item in zip(keys, values):
                self.items_list.append(item)

    mapping = MappingSubclass(range(3))
    mapping.update(mapping.items_list, ['zero', 'one', 'two'])
    assert_equals(mapping.items_list, [0, 1, 2, (0, 'zero'), (1, 'one'), (2, 'two')])
