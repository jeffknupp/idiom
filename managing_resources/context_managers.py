"""
Use Context Managers to ensure resources are properly managed
Similar to the RAII principle in languages like C++ and D, context managers
(objects meant to be used with the ```with``` statement) can make resource
management both safer and more explicit. The canonical example is file IO.
In the Harmful code below, what happens if ```some_function_that_throws_exceptions``` does, in fact, throw an exception? Since we haven't caught it in the code listed, it will propagate up the stack. We've hit an exit point in our code that might have been overlooked, and we now have no way to close the opened file. In addition to those in the standard libraries (for working with things like file IO, synchronization, managing mutable state) developers are free to create their own.
"""

import inspect
import warnings
from nose.tools.trivial import assert_false, assert_raises

class WarningException(Exception):
    pass

def file_warning(*args, **kwargs):
    raise WarningException()

def some_function_that_throws_exceptions(line):
    raise Exception()

warnings.showwarning = file_warning
path_to_file = inspect.getfile(inspect.currentframe())

def test_idiomatic():
    with assert_raises(Exception):
        with open(path_to_file, 'r') as file_handle:
            for line in file_handle:
                if some_function_that_throws_exceptions(line):
                    print('No! An Exception!')
        # No need to explicitly call 'close'. Handled by the File context manager

def test_harmful():
    with assert_raises(Exception), assert_raises(WarningException):
        file_handle = open(path_to_file, 'r')
        for line in file_handle.readlines():
            if some_function_that_throws_exceptions(line):
                print('No! An Exception!')
