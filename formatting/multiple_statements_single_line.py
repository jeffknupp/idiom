"""
Avoid placing multiple statements on a single line
Though the language definition allows one to use ``;``
to delineate statements, doing so without reason makes one's
code harder to read. When multiple statements occurr on the same
line as an ``if``, ``else``, or ``elif``, the situation is even
further confused.
"""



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

    assert rewrite_code_ == True
    assert make_it_more_readable_ == True

def test_harmful():
    if this_is_bad_code: rewrite_code(); make_it_more_readable();

    assert rewrite_code_ == True
    assert make_it_more_readable_ == True
