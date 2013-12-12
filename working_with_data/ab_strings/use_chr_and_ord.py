"""
Use ``ord`` to get the ASCII code of a character and ``ord`` to get the character from an ASCII code
It's often useful to be able to make use of the ASCII value of a character (in
string hashing, for example). It is likewise useful to be able to translate in
the "other direction", from ASCII code to character.

Python has two oft-overlooked built-in functions, ``chr`` and ``ord``, that are
used to perform these translations.

"""

some_string = 'a'

def test_harmful():
    """
    >>> test_idiomatic()
    97
    """
    hash_value = 0
    character_hash = {
            'a': 97, 
            'b': 98,
            'c': 99,
            # ...
            'y': 121,
            'z': 122,
            }
    for e in some_string:
        hash_value += character_hash[e]

    return hash_value

def test_idiomatic():
    """
    >>> test_idiomatic()
    97
    """
    hash_value = 0
    for e in some_string:
        hash_value += ord(e)
    return hash_value
