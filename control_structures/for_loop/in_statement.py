"""
####Use the *in* keyword to iterate over an Iterable
Programmers coming languages lacking a for_each style construct are used to iterating over a container by accessing elements via index. Python's ```in``` keyword handles this gracefully.
"""

def test_idiomatic():
    """
    >>> test_idiomatic()
    Larry
    Moe
    Curly
    """
    my_list = ['Larry', 'Moe', 'Curly']
    for element in my_list:
        print (element)


def test_harmful():
    """
    >>> test_harmful()
    Larry
    Moe
    Curly
    """
    my_list = ['Larry', 'Moe', 'Curly']
    index = 0
    while index < len(my_list):
        print (my_list[index])
        index += 1
