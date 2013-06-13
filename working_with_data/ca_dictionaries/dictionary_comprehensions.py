"""
Use a ``dict comprehension`` to build a ``dict`` clearly and efficiently
The ``list comprehension`` is a well-known Python construct. Less well known is
the ``dict comprehension``. Its purpose is identical: to construct a ``dict`` in
place using the widely understood ``comprehension`` syntax.
"""

class User():
    def __init__(self, name, email=None):
        self.name = name
        self.email = email

larry = User('Larry', 'larry@gmail.com')
moe = User('Moe')
curly = User('Curly', 'curly@gmail.com')
users_list = [larry, moe, curly]


def test_harmful():
    user_email = {}
    for user in users_list:
        if user.email:
            user_email[user.name] = user.email

    assert user_email['Larry'] == 'larry@gmail.com'
    assert user_email['Curly'] == 'curly@gmail.com'
    assert 'Moe' not in user_email

def test_idiomatic():
    user_email = {user.name: user.email
                  for user in users_list if user.email}

    assert user_email['Larry'] == 'larry@gmail.com'
    assert user_email['Curly'] == 'curly@gmail.com'
    assert 'Moe' not in user_email
