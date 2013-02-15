"""
Use ``sys.exit`` in your script to return proper error codes
Python scripts should be good shell citizens. It's tempting to jam a bunch of
code after the ``if __name__ == '__main__'`` statement and not return anything.
Avoid this temptation.

Create a ``main`` function that contains the code to be
run as a script. Use ``sys.exit`` in ``main`` to return error codes if something
goes wrong or zero if everything runs to completion. The only code under the
``if __name__ == '__main__'`` statement should call ``sys.exit`` with the return
value of your ``main`` function as the parameter.

By doing this, we allow the script to be used in Unix pipelines, to be monitored
for failure without needing custom rules, and to be called by other programs
safely.
"""

import sys
import pytest

sys.argv = [None, None]

def do_stuff(argument):
    return True

def do_stuff_with_result(result):
    pass

def test_harmful():
    __name__ = '__main__' ##X
    if __name__ == '__main__':
        import sys

        # What happens if no argument is passed on the 
        # command line?
        if len(sys.argv) > 1:
            argument = sys.argv[1]
            result = do_stuff(argument)
            # Again, what if this is False? How would other 
            # programs know?
            if result:
                do_stuff_with_result(result)

def test_idiomatic():
    __name__ = '__main__' ##X

    def main():
        import sys
        if len(sys.argv) < 2:
            # Calling sys.exit with a string automatically 
            # prints the string to stderr and exits with
            # a value of '1' (error)
            sys.exit('You forgot to pass an argument')
        argument = sys.argv[1]
        result = do_stuff(argument)
        if not result:
            sys.exit(1)  
            # We can also exit with just the return code

        do_stuff_with_result(result)

        # Optional, since the return value without this return 
        # statment would default to None, which sys.exit treats 
        # as 'exit with 0'
        return 0

    # The three lines below are the canonical script entry 
    # point lines. You'll see them often in other Python scripts
    if __name__ == '__main__':
        with pytest.raises(SystemExit): ##X
            sys.exit(main())

assert test_harmful() == None
