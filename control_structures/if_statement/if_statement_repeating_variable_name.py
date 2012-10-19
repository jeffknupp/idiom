"""
####Avoid repeating variable name in compound if Statement
When one wants to check against a number of values, repeatedly listing the variable whose value is being checked is unnecessarily verbose. Using a temporary collection makes the intention clear.
"""
from nose.tools.trivial import assert_true
name = 'Tom'

def run_asserts(local_dict, global_dict):
    assert_true(local_dict.get('is_generic_name'))

def test_idiomatic():
    is_generic_name = False
    if name in ('Tom', 'Dick', 'Harry'):
        is_generic_name = True

    run_asserts(locals(), globals())

def test_harmful():
    is_generic_name = False
    name = 'Tom'
    if name == 'Tom' or name == 'Dick' or name == 'Harry':
        is_generic_name = True

    run_asserts(locals(), globals())
