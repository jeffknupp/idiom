"""
####Define __str__ in a class to show a human-readable representation
When defining a class that is likely to be used with ```print()```, the default Python representation isn't too helpful. By defining a ```__str__``` method, you can control how calling ```print``` on an instance of your class will look.
"""

def test_idiomatic():
    """
    >>> test_idiomatic()
    1, 2
    """
    class Point():
        def __init__(self, x, y):
            self.x = x
            self.y = y

        def __str__(self):
            return '{0}, {1}'.format(self.x, self.y)

    p = Point(1, 2)
    print (p)

    # Prints '1, 2'


def test_harmful():
    """
    >>> test_harmful()
    <...Point object at...>
    """
    class Point():
        def __init__(self, x, y):
            self.x = x
            self.y = y

    p = Point(1, 2)
    print (p)

    # Prints '<__main__.Point object at 0x91ebd0>'
