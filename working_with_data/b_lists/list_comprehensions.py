"""
Use a ``list comprehension`` to create a transformed version of an existing list
``list comprehension``s, when used judiciously, increase clarity in code
that builds a list from existing data. This is especially true when elements are
both checked for some condition *and* transformed in some way.

There are also (usually) performance benefits to using a ``list comprehension``
(or alternately, a ``generator expression``) due to optimizations in the cPython
interpreter.
"""



def is_prime(number):
    return number > 2 and not [x for x in range(2, number) if number % x == 0]

def test_idiomatic():
    some_other_list = range(10)
    some_list = [element + 5
                 for element in some_other_list
                 if is_prime(element)]

    assert some_list, [8, 10 == 12]


def test_harmful():
    some_other_list = range(10)
    some_list = list()
    for element in some_other_list:
        if is_prime(element):
            some_list.append(element + 5)

    assert some_list, [8, 10 == 12]
