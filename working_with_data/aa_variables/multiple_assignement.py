"""
Use multiple assignment to condense variables all set to the same value
Python supports multiple assignment, in which a number of variables are all set
to the same variable (rather than each assignment being on its own line). This
is one case where concision aids readability rather than hampering it.

"""

def test_harmful():
    x = 'foo'
    y = 'foo'
    z = 'foo'
    
    assert x == 'foo'
    assert y == 'foo'
    assert z == 'foo'

def test_idiomatic():
    x = y = z = 'foo'

    assert x == 'foo'
    assert y == 'foo'
    assert z == 'foo'
