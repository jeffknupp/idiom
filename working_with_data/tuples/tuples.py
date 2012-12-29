"""
Use tuples to unpack data
In Python, it is possible to 'unpack' data for multiple assignment. Those familiar with LISP may know this as 'desctructuring bind'.
"""

def test_idiomatic():
    """
    >>> test_idiomatic()
    Fido the dog is 10 years old
    """
    list_from_comma_seperated_value_file = ['dog', 'Fido', 10]
    (animal, name, age) = list_from_comma_seperated_value_file
    print ('{name} the {animal} is {age} years old'.format(animal=animal, name=name, age=age))


def test_harmful():
    """
    >>> test_harmful()
    Fido the dog is 10 years old
    """
    list_from_comma_seperated_value_file = ['dog', 'Fido', 10]
    animal = list_from_comma_seperated_value_file[0]
    name = list_from_comma_seperated_value_file[1]
    age = list_from_comma_seperated_value_file[2]
    print ('{name} the {animal} is {age} years old'.format(animal=animal, name=name, age=age))
