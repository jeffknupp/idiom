"""
Use the underscore as a placeholder for data that will not be used in a tuple
When setting a tuple equal to some ordered data, oftentimes not all of the data will actually be used. Instead of creating throwaway variables with confusing names, use the ```_``` as a placeholder to tell the reader 'this data will be discarded.'
"""

from nose.tools.trivial import assert_equals
from collections import namedtuple

def get_user_info(user):
    return (user.name, user.age, user.address, user.nickname)

User = namedtuple('User', ['name', 'age', 'address', 'nickname'])
user = User('Jeffrey', 29, '123 Foo St', 'Jeff')

def test_idiomatic():
    (name, age, _, _) = get_user_info(user)
    if age > 21:
        output = '{name} can drink!'.format(name=name)
    # "Clearly, only name and age are interesting"

    assert_equals(output, 'Jeffrey can drink!')

def test_harmful():
    (name, age, temp, temp2) = get_user_info(user)
    if age > 21:
        output = '{name} can drink!'.format(name=name)
    # "Wait, where are temp and temp2 being used?"

    assert_equals(output, 'Jeffrey can drink!')
