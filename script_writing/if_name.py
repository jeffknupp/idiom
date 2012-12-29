"""
Use the 'if __name__=='__main__'' pattern to mark main entry point for a script
Unlike the ```main()``` function available in some languages, Python has no built-in notion of a main entry point into a script.  Rather, the interpreter immediately begins executing statements upon loading a Python source file. Rather than make a reader guess where your script actually 'starts', use the following idiom to create a 'main' function.
"""

import sys

sys.argv = ['dummy', '4', '2']
__name__ = '__main__'

def test_idiomatic():
    """
    >>> test_idiomatic()
    2.0
    """
    import sys
    import os

    def divide(a, b):
        return a/b

    if __name__ == '__main__':
        first_number = float(sys.argv[1])
        second_number = float(sys.argv[2])
        if second_number != '0':
            print(divide(first_number, second_number))

def test_harmful():
    """
    >>> test_harmful()
    2.0
    """
    import sys
    import os

    FIRST_NUMBER = float(sys.argv[1])
    SECOND_NUMBER = float(sys.argv[2])

    def divide(a, b):
        return a/b

    if SECOND_NUMBER != '0':
        print(divide(FIRST_NUMBER, SECOND_NUMBER))
