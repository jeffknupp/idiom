"""
Use underscores in function and variable names to help mark "private" data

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
"""

from nose.tools.trivial import assert_true, assert_false, assert_raises, assert_equal

def test_harmful():

    class Foo():
        def __init__(self):
            self.id = 8
            self.value = self.get_value()

        def get_value(self):
            pass

        def should_destroy_earth(self):
            return self.id == 42

    class Baz(Foo):
        def get_value(self, some_new_parameter):
            pass

    class Qux(Foo):
        def __init__(self):
            super(Qux, self).__init__()
            self.id = 42 # No relation to Foo's id, purely coincidental


    assert_raises(TypeError, Baz)
    assert_true(Qux().should_destroy_earth())

def test_idiomatic():

    class Foo():
        def __init__(self):
            self.__id = 8
            self.__value = self.__get_value()

        def get_value(self):
            pass

        def should_destroy_earth(self):
            return self.__id == 42

        __get_value = get_value


    class Baz(Foo):

        def get_value(self, some_new_parameter):
            pass

    class Qux(Foo):
        def __init__(self):
            self.id = 42 # No relation to Foo's id, purely coincidental
            super(Qux, self).__init__()


    assert_true(Baz())
    assert_equal(Qux().id, 42)
    assert_false(Qux().should_destroy_earth())
