"""
Use leading underscores in function and variable names to denote "private" data

All attributes of a class, be they data or functions, are inherently "public" in Python.
A client is free to add attributes to a class after it's been defined. In addition,
if the class is meant to be inherited from, a subclass may unwittingly change an attribute of
the base class. Lastly, it's generally useful to be able to signal to users of your class that certain
portions are logically public (and won't be changed in a backwards incompatible way) while other attributes
are purely internal implementation artifacts and shouldn't be used directly by client code using the class.

A number of widely followed conventions have arisen to make the author's intention more explicit and help avoid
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
making it far less likely someone who subclasses your class will inadvertently replace your class's attribute with something unintended.
If `Foo` is a class,  the definition `def __bar()` will be 'mangled' to `_classname__attributename`.
"""

import pytest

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
            """Since 'get_value' is called from the base class's
            __init__ method and the base class definition doesn't
            take a parameter, trying to create a Baz instance will 
            fail.

            """
            pass

    class Qux(Foo):
        """We aren't aware of Foo's internals, and we innocently
        create an instance attribute named 'id' and set it to 42. 
        This overwrites Foo's id attribute and we inadvertently 
        blow up the earth.

        """
        def __init__(self):
            super(Qux, self).__init__()
            self.id = 42 
            # No relation to Foo's id, purely coincidental

    q = Qux()
    with pytest.raises(TypeError): ##X
        b = Baz() ##X
    ##!b = Baz()  # Raises 'TypeError'
    ##!q.should_destroy_earth()  # returns True
    ##!q.id == 42  # returns True
    assert q.should_destroy_earth()
    assert q.id == 42

def test_idiomatic():

    class Foo():
        def __init__(self):
            """Since 'id' is of vital importance to us, we don't 
            want a derived class accidentally overwriting it. We'll
            prepend with double underscores to introduce name 
            mangling.
            """
            self.__id = 8
            self.value = self.__get_value() # Our 'private copy'

        def get_value(self):
            pass

        def should_destroy_earth(self):
            return self.__id == 42

        # Here, we're storing an 'private copy' of get_value,
        # and assigning it to '__get_value'. Even if a derived 
        # class overrides get_value is a way incompatible with 
        # ours, we're fine
        __get_value = get_value



    class Baz(Foo):
        def get_value(self, some_new_parameter):
            pass

    class Qux(Foo):
        def __init__(self):
            """Now when we set 'id' to 42, it's not the same 'id' 
            that 'should_destroy_earth' is concerned with. In fact, 
            if you inspect a Qux object, you'll find it doesn't 
            have an __id attribute. So we can't mistakenly change 
            Foo's __id attribute even if we wanted to.

            """
            self.id = 42 
            # No relation to Foo's id, purely coincidental
            super(Qux, self).__init__()

    q = Qux()
    ##!b = Baz()  # Works fine now
    ##!q.should_destroy_earth()  # returns False
    ##!q.id == 42  # returns True
    assert Baz()
    assert q.id == 42
    assert not q.should_destroy_earth()
    with pytest.raises(AttributeError):
        getattr(q, '__id')
