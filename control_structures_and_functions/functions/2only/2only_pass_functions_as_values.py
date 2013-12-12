"""
Learn to treat functions as values
In Python, *everything* is an object, and this includes functions. Functions can
be assigned to variables, passed to other functions, and returned as results
from function calls (programming using these techniques is sometimes referred to
as ``functional programming``). Sometimes, using functions in this way makes code much more
clear than the non-functional alternative.

"""

def test_harmful():
    """
    >>> test_harmful()
    2
    <BLANKLINE>
    3
    <BLANKLINE>
    3
    <BLANKLINE>
    4
    <BLANKLINE>
    0
    <BLANKLINE>
    -1
    <BLANKLINE>
    1
    <BLANKLINE>
    0
    <BLANKLINE>
    1
    <BLANKLINE>
    2
    <BLANKLINE>
    2
    <BLANKLINE>
    4
    <BLANKLINE>
    1
    <BLANKLINE>
    0
    <BLANKLINE>
    2
    <BLANKLINE>
    1
    <BLANKLINE>
    """
    def print_addition_table():
        for x in range(1, 3):
            for y in range(1, 3):
                print(str(x + y) + '\n')

    def print_subtraction_table():
        for x in range(1, 3):
            for y in range(1, 3):
                print(str(x - y) + '\n')

    def print_multiplication_table():
        for x in range(1, 3):
            for y in range(1, 3):
                print(str(x * y) + '\n')

    def print_division_table():
        for x in range(1, 3):
            for y in range(1, 3):
                print(str(x / y) + '\n')

    print_addition_table()
    print_subtraction_table()
    print_multiplication_table()
    print_division_table()

def test_idiomatic():
    """
    >>> test_idiomatic()
    2
    <BLANKLINE>
    3
    <BLANKLINE>
    3
    <BLANKLINE>
    4
    <BLANKLINE>
    0
    <BLANKLINE>
    -1
    <BLANKLINE>
    1
    <BLANKLINE>
    0
    <BLANKLINE>
    1
    <BLANKLINE>
    2
    <BLANKLINE>
    2
    <BLANKLINE>
    4
    <BLANKLINE>
    1
    <BLANKLINE>
    0
    <BLANKLINE>
    2
    <BLANKLINE>
    1
    <BLANKLINE>
    """
    import operator as op

    def print_table(operator):
        for x in range(1, 3):
            for y in range(1, 3):
                print(str(operator(x, y)) + '\n')

    # op.add, sub, mul, and div are all functions witht the same implementation
    # as their literal equivalents (i.e. `op.add` is the same as `+`)
    for operator in (op.add, op.sub, op.mul, op.div):
        print_table(operator)


