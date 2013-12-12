"""
Use ``if`` and ``else`` as a short ternary operator replacement
Python does not have the ternary operator (e.g. "x ? True : False") that a
number of other languages have. It does, however, defer the setting of a value
until checking conditionals, so the alternate form below may be used. A word of
warning: with anything more than a very simple statement, the ternary operator
solution is more confusing than helpful. Use this with caution.

"""

def test_harmful():
    """
    >>> test_harmful()
    1
    """
    foo = True
    value = 0

    if foo:
        value = 1

    print(value)

def test_idiomatic():
    """
    >>> test_idiomatic()
    1
    """
    foo = True

    value = 1 if foo else 0

    print(value)
