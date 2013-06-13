"""
Use the ``in`` keyword to iterate over an ``iterable``
Programmers coming from languages lacking a `for_each` style construct are used to
iterating over a container by accessing elements via index. Python's ``in`` keyword
handles this gracefully.
"""

def test_idiomatic():
    my_list = ['Larry', 'Moe', 'Curly']
    for element in my_list:
        print (element)


def test_harmful():
    my_list = ['Larry', 'Moe', 'Curly']
    index = 0
    while index < len(my_list):
        print (my_list[index])
        index += 1
