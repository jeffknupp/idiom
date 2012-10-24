"""
Prepend 'private' class members with a single underscore

All attributes of a class, be they data or functions, are inherently "public" in Python.
A client is free to add attributes to a class after it's been defined. In addition,
if the class is meant to be inherited from, a subclass may unwittingly change an attribute of
the base class. Lastly, it's generally useful to be able to signal to users of your class that certain
portions are logically public (and won't be changed in a backwards incompatible way) while other attributes
are purely internal implementation artifacts and shouldn't be used directly by client code using the class.

A number of widely followed conventions have arrisen to make the author's intention more explicit and help avoid
unintentional naming conflicts. While the following two idioms are commonly referred to as 'nothing
more than conventions,' both of them, in fact, alter the behavior of the interpreter when used.

First, attributes to be 'protected', which are not meant to be used directly by clients,
should be prefixed with a single underscore.  Second, 'private' attributes not meant to be accessible by a
subclass should be prefixed by  *two underscores*. Of course, these are (mostly) merely conventions.
Nothing would stop a client from being able to access your 'private' attributes, but the convention is so widely
used you likely won't run into developers that purposely choose not to honor it. It's just another example of the Python
community settling on a single way of accomplishing something.

Before, I hinted that the single and double underscore prefix were more than mere conventions. Few developers are aware of the
fact that prepending attribute names in a class *does actually do something*. Prepending a single underscore means that the
symbol won't be imported if the '__all__' idiom is used. Prepending two underscores to an attribute name invokes Python's name mangling. This has the effect of
making it far less likely somone who subclasses your class with inadvertently replace your class's attribute with something unintended.
If ```Foo``` is a class,  the definintion ```def __bar()``` will be 'mangled' to _classname__attributename.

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
