"""
Use a ``set comprehension`` to generate sets concisely
The ``set comprehension`` syntax is relatively new in Python and, therefore,
often overlooked. Just as a ``list`` can be generated using a 
``list comprehension``, a ``set`` can be generated using a ``set
comprehension``. In fact, the syntax is nearly identical (modulo the enclosing
characters).
"""


class User():
    def __init__(self, first_name):
        self.first_name = first_name

users = [User(name) for name in ['Larry', 'Curly', 'Curly', 'Moe']]


def test_harmful():
    users_first_names = set()
    for user in users:
        users_first_names.add(user.first_name)

    assert len(users_first_names) == 3

def test_idiomatic():
    users_first_names = {user.first_name for user in users}

    assert len(users_first_names) == 3
