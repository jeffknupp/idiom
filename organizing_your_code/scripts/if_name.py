"""
Use the ``if __name__ == '__main__'`` pattern to allow a file to be both imported and run directly
Unlike the `main()` function available in some
languages, Python has no built-in notion of a main entry point.  Rather,
the interpreter immediately begins executing statements upon loading a
Python source file. If you want a file to function both as an importable
Python module and a stand-alone script, use the ``if __name__ == '__main__'``
idiom.
"""

import sys
import pytest



def test_idiomatic():
    """
    >>> test_idiomatic()
    2.0
    """
    sys.argv = ['dummy', 4, 2] ##X
    __name__ = '__main__' ##X
    ##!import sys
    import os

    def divide(a, b):
        return a / b

    # Will only run if script is executed directly,
    # not when the file is imported as a module
    if __name__ == '__main__':
        first_number = float(sys.argv[1])
        second_number = float(sys.argv[2])
        if second_number != 0:
            print(divide(first_number, second_number))


def test_harmful():
    """
    >>> test_idiomatic()
    2.0
    """
    sys.argv = ['dummy', 4, 2] ##X
    ##!import sys
    import os

    FIRST_NUMBER = float(sys.argv[1])
    SECOND_NUMBER = float(sys.argv[2])

    def divide(a, b):
        return a / b

    # I can't import this file (for the super
    # useful 'divide' function) without the following
    # code being executed.
    if SECOND_NUMBER != 0:
        print(divide(FIRST_NUMBER, SECOND_NUMBER))
