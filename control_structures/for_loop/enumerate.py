"""
Use the ``enumerate`` function in loops instead of creating an "index" variable
Programmers coming from other languages are used to explicitly declaring a
variable to track the index of a container in a loop. For example, in C++:

~~~~{.cpp}
    for (int i=0; i < container.size(); ++i)
    {
        // Do stuff
    }
~~~~

In Python, the ``enumerate`` built-in function handles this role.
"""

def test_idiomatic():
    """
    >>> test_idiomatic()
    0 Larry
    1 Moe
    2 Curly
    """
    my_container = ['Larry', 'Moe', 'Curly']
    for index, element in enumerate(my_container):
        print ('{} {}'.format(index, element))


def test_harmful():
    """
    >>> test_harmful()
    0 Larry
    1 Moe
    2 Curly
    """
    my_container = ['Larry', 'Moe', 'Curly']
    index = 0
    for element in my_container:
        print ('{} {}'.format(index, element))
        index += 1
