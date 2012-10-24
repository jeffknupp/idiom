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
"""

from nose.tools.trivial import assert_raises

def test_harmful():

    class User():
        Root, Normal = 0, 1

        def __init__(self, name, id_number):
            self.name = name
            self.id_number = id_number
            self.privledge = self.calculate_priveledges()

        def calculate_priveledges(self):
            if self.id_number == 0:
                return self.Root
            else:
                return self.Normal

        def can_deploy_software(self):
            return self.privledge == self.Root

    # ... and later ...

    class SuperUser(User):
        Admin, Developer = 2, 3

        def calculate_priveledges(self, id_number, user_level):
            if user_level > 0:
                if id_number < 10:
                    return self.Admin
                else:
                    return self.Developer
            else:
                return super(SuperUser, self).calculate_priveledges(id_number)

        def can_erase_filesystem(self):
            return self.privledge in ('Root', 'Admin', 'Developer')

    with assert_raises(TypeError):
        jeff = SuperUser('Jeff', 0)
        print (jeff.can_erase_filesystem())


def test_idiomatic():

    class User():
        Root, Normal = 0, 1

        def __init__(self, name, id_number):
            self.name = name
            self.id_number = id_number
            self.privledge = self.__calculate_priveledges(id_number)

        def __calculate_priveledges(self, id_number):
            if id_number == 0:
                return self.Root
            else:
                return self.Normal

        calculate_priveledges = __calculate_priveledges

        def can_deploy_software(self):
            return self.privledge == self.Root

    # ... and later ...

    class SuperUser(User):

        Admin, Developer = 2, 3

        def calculate_priveledges(self, id_number, user_level):
            if user_level > 0:
                if id_number < 10:
                    return self.Admin
                else:
                    return self.Developer
            else:
                return super(SuperUser, self).calculate_priveledges(id_number)

        def can_deploy_software(self):
            return self.privledge in (self.Root, self.Admin, self.Developer)

    jeff = SuperUser('Jeff', 1)
    print (jeff.can_deploy_software())
