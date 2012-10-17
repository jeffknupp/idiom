"""
####Use tuples to unpack data
In Python, it is possible to 'unpack' data for multiple assignment. Those familiar with LISP may know this as 'desctructuring bind'.
"""

def test_idiomatic():
list_from_comma_seperated_value_file = ['dog', 'Fido', 10]
(animal, name, age) = list_from_comma_seperated_value_file


def test_harmful():
list_from_comma_seperated_value_file = ['dog', 'Fido', 10]
animal = list_from_comma_seperated_value_file[0]
name = list_from_comma_seperated_value_file[1]
age = list_from_comma_seperated_value_file[2]
