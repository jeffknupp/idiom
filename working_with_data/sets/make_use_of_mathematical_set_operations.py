"""
Understand and use the mathematical ``set`` operations
`sets` are an easy to understand data structure. Like a ``dict`` with keys but
no values, the ``set`` class implements the ``Iterable`` and ``Container`` 
interfaces. Thus, a ``set`` can be used in a ``for`` loop or as the subject of
an ``in`` statement.

For programmers who haven't seen a Set data type before, it may appear
to be of limited use. Key to understanding their usefulness is understanding
their origin in mathematics. [Set Theory](http://en.wikipedia.org/wiki/Set_theory) is the branch
of mathematics devoted to the study of sets. Understanding the basic
mathematical set operations is the key to harnessing their power. 

Don't worry; you don't need a degree in math to understand or use sets. You just
need to remember a few simple operations:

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
that appear in both of these `lists`," are common. Any time you need to choose
elements from two or more sequences based on properties of sequence membership,
**look to use a ``set``**.

Below, we'll explore some typical examples.
"""


class User():
    def __init__(self, name):
        self.name = name

jeff = User('Jeff')
larry = User('Larry')
moe = User('Moe')
curly = User('Curly')

def get_list_of_most_active_users():
    return [larry, moe, curly, jeff]

def get_list_of_most_popular_users():
    return [larry, curly]


def test_harmful():
    def get_both_popular_and_active_users():
        # Assume the following two functions each return a 
        # list of user names
        most_popular_users = get_list_of_most_popular_users()
        most_active_users = get_list_of_most_active_users()
        popular_and_active_users = []
        for user in most_active_users:
            if user in most_popular_users:
                popular_and_active_users.append(user)

        return popular_and_active_users


    assert len(get_both_popular_and_active_users()) == 2

def test_idiomatic():

    def get_both_popular_and_active_users():
        # Assume the following two functions each return a 
        # list of user names
        return(set(
            get_list_of_most_active_users()) & set(
                get_list_of_most_popular_users()))

    assert len(get_both_popular_and_active_users()) == 2
