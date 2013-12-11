"""
Use ``return`` to evaluate expressions in addition to returning values
Often times, functions you write will return values. It is useful, however, to
keep in mind that the ``return`` statement actually returns the result of evaluating
an expression (e.g. `return is_hotdog == True`). It just so happens that lone variables
evaluate to themselves (e.g. `return 3`).

Knowing this, it's simple and more concise to simply return the result of an
expression rather than creating a new variable to hold that result simply so you
can return the variable on the next line.

"""

def test_harmful():

    def all_equal(a, b, c):
        result = False
        if a == b == c:
            result = True
        return result

    assert all_equal(1, 1, 1)
    assert not all_equal(1, 2, 3)

def test_idiomatic():

    def all_equal(a, b, c):
        return a == b == c

    assert all_equal(1, 1, 1)
    assert not all_equal(1, 2, 3)
