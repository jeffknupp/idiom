"""
Avoid placing conditional branch code on the same line as the colon
Using indentation to indicate scope (like you already do everywhere
else in Python) makes it easy to determine what will
be executed as part of a conditional statement. ``if``, ``elif``,
and ``else`` statements should always be on their own line. No
code should follow the `:`.
"""



def test_idiomatic():
    """
    >>> test_harmful()
    Jeff
    New York, NY
    """
    name = 'Jeff'
    address = 'New York, NY'

    if name:
        print(name)
    print(address)

def test_harmful():
    """
    >>> test_harmful()
    Jeff
    New York, NY
    """
    name = 'Jeff'
    address = 'New York, NY'

    if name: print(name)
    print(address)
