"""
Chain comparisons to make if statements more concise
When using if statements, make sure you're making the most out of the fact that
comparisons can be chained arbitrarily. It both makes the statements more
concise and can have a positive effect on performance.

"""

x = y = z = 3

def test_harmful():
    if x <= y and y <= z:
        return True

def test_idiomatic():
    if x <= y <= z:
        return True
