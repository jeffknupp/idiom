"""
Understand and use the mathematical ``set`` operations
`sets` are an easy to understand data structure. Like a ``dict`` with keys but
no values, the ``set`` class implements the ``Iterable`` and ``Container`` 
interfaces. Thus, a ``set`` can be used in a ``for`` loop or with the ``in``
statement.

For programmers who haven't seen a Set data type before, it may appear
to be of limited use. The power of the ``set`` derives from its origin in
mathematics. [Set Theory](http://en.wikipedia.org/wiki/Set_theory) is the branch
of mathematics devoted to the study of sets. Understanding basic set 
operations is the key to harnessing their power. 

Don't worry; you don't need a degree in math to understand or use sets. You just
need to remember a few simple set operations:

Union
: The union of sets `A` and `B` (written `A | B` in Python) is the set of
elements in `A`, `B`, or both `A` and `B`.

Intersection
: The intersection of sets `A` and `B` (written `A & B` in Python) is the set
of elements in both `A` and `B`.

Difference
: The difference of sets `A` and `B` (written `A - B` in Python) is the set of
elements in `A` but not `B`. *Note: order matters here. `A - B` is not 
necessarily the same as `B - A`.

Symmetric Difference
: The symmetric difference of sets `A` and `B` (written `A ^ B` in Python) is 
the set of elements in either `A` or `B`, but not both `A` *and* `B`.

When working with lists of data, questions like "How do I find all the elements 
that appear in both of these `lists`," are common. Any time you have
multiple sequences and need to determine some subset of their elements
(based on which elements occur in which sequence), **look to use a ``set``**.
"""


class User():
    def __init__(self, first_name):
        self.first_name = first_name

users = [User(name) for name in ['Larry', 'Curly', 'Curly', 'Moe']]


def test_harmful():
    users_first_names = set()
    for user in users:
        users_first_names.add(user.first_name)

    assert len(users_first_names) == 3

def test_idiomatic():
    users_first_names = {user.first_name for user in users}

    assert len(users_first_names) == 3
