"""
Avoid repeating variable name in compound if Statement
When one wants to check against a number of values, repeatedly listing the variable whose value is being checked is unnecessarily verbose. Using a temporary collection makes the intention clear.
"""


def test_idiomatic():
    name = 'Tom'
    is_generic_name = name in ('Tom', 'Dick', 'Harry')

    assert is_generic_name

def test_harmful():
    is_generic_name = False
    name = 'Tom'
    if name == 'Tom' or name == 'Dick' or name == 'Harry':
        is_generic_name = True

    assert is_generic_name
