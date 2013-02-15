"""
Use a ``context manager`` to ensure resources are properly managed
Similar to the *RAII* principle in languages like C++ and D,
``context managers`` (objects meant to be used with the ``with``
statement) can make resource management both safer and more explicit.
The canonical example is file IO.

Take a look at the "Harmful" code below. What happens if
`raise_exception` does, in fact, raise an exception?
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

def raise_exception(line):
    raise Exception()

def test_idiomatic():
    with pytest.raises(Exception): ##X
        with open(path_to_file, 'r') as file_handle:
            for line in file_handle:
                if raise_exception(line):
                    print('No! An Exception!')
        # No need to explicitly call 'close'. 
        # This is handled by the File context manager


def test_harmful():
    with pytest.raises(Exception): ##X
        file_handle = open(path_to_file, 'r')
        for line in file_handle.readlines():
            if raise_exception(line):
                print('No! An Exception!')

