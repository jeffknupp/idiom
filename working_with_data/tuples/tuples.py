"""
Use tuples to unpack data
In Python, it is possible to 'unpack' data for multiple assignment. Those familiar with LISP may know this as 'desctructuring bind'.
"""

from nose.tools.trivial import assert_equals

def test_idiomatic():
    list_from_comma_seperated_value_file = ['dog', 'Fido', 10]
    (animal, name, age) = list_from_comma_seperated_value_file
    output = ('{name} the {animal} is {age} years old'.format(animal=animal, name=name, age=age))

    assert_equals(output, 'Fido the dog is 10 years old')

def test_harmful():
    list_from_comma_seperated_value_file = ['dog', 'Fido', 10]
    animal = list_from_comma_seperated_value_file[0]
    name = list_from_comma_seperated_value_file[1]
    age = list_from_comma_seperated_value_file[2]
    output = ('{name} the {animal} is {age} years old'.format(animal=animal, name=name, age=age))

    assert_equals(output, 'Fido the dog is 10 years old')
