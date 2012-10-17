"""
####Use list comprehensions to create lists that are subsets of existing data
List comprehensions, when used judiciously, increase clarity in code that builds a list from existing data. Especially when data is both checked for some condition *and* transformed in some way, list comprehensions make it clear what's happening. There are also (usually) performance benefits to using list comprehensions (or alternately, set comprehensions) due to optimizations in the cPython interpreter.
"""

from nose.tools.trivial import assert_equals

def is_prime(number):
    return number > 2 and not [x for x in range(2, number) if number % x == 0]

def test_idiomatic():
    some_other_list = range(10)
    my_weird_list_of_numbers = [element + 5 for element in some_other_list if is_prime(element)]

    assert_equals(my_weird_list_of_numbers, [8, 10, 12])


def test_harmful():
    some_other_list = range(10)
    my_weird_list_of_numbers = list()
    for element in some_other_list:
        if is_prime(element):
            my_weird_list_of_numbers.append(element + 5)

    assert_equals(my_weird_list_of_numbers, [8, 10, 12])
