"""
Use a ``context manager`` to ensure resources are properly managed
Similar to the *RAII* principle in languages like C++ and D,
``context managers`` (objects meant to be used with the ``with``
statement) can make resource management both safer and more explicit.
The canonical example is file IO.

Take a look at the "Harmful" code below. What happens if
`some_function_that_throws_exceptions` does, in fact, throw an exception?
Since we haven't caught it in the code below, it will propagate up the stack.
We've hit an exit point in our code that might have been overlooked, and
we now have no way to close the opened file.

There are a number of classes in the standard library that support or
use a ``context manager``. In addition, user defined classes can be easily
made to work with a ``context manager`` by defining ``__enter__`` and
``__exit__`` methods. Functions may be wrapped with ``context managers``
through the ``contextlib`` module.
"""

import inspect
import pytest

def some_function_that_throws_exceptions(line):
    raise Exception()

path_to_file = inspect.getfile(inspect.currentframe())

def test_idiomatic():
    with pytest.raises(Exception): ##X
        with open(path_to_file, 'r') as file_handle:
            for line in file_handle:
                if some_function_that_throws_exceptions(line):
                    print('No! An Exception!')
        # No need to explicitly call 'close'. Handled by the File context manager


def test_harmful():
    with pytest.raises(Exception): ##X
        file_handle = open(path_to_file, 'r')
        for line in file_handle.readlines():
            if some_function_that_throws_exceptions(line):
                print('No! An Exception!')

