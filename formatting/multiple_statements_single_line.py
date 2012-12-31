"""
Avoid having multiple statements on a single line
Though the language definition allows one to use a semi-colon to delineate statements, doing so without reason makes one's code harder to read. Typically violated with the previous rule.
"""

from nose.tools.trivial import assert_equals

rewrite_code_ = False
make_it_more_readable_ = False
this_is_bad_code = True

def rewrite_code():
    global rewrite_code_
    rewrite_code_ = True

def make_it_more_readable():
    global make_it_more_readable_
    make_it_more_readable_ = True


def test_idiomatic():
    if this_is_bad_code:
        rewrite_code()
        make_it_more_readable()

    assert_equals(rewrite_code_, True)
    assert_equals(make_it_more_readable_, True)

def test_harmful():
    if this_is_bad_code: rewrite_code(); make_it_more_readable();

    assert_equals(rewrite_code_, True)
    assert_equals(make_it_more_readable_, True)
