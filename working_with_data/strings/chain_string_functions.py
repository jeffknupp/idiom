"""
Chain functions to make a simple series of transformations more clear
When applying a simple sequence of transformations on some datum, *chaining* the calls in a single expression is often more clear than creating a temporary variable for each step of the transformation. Too much chaining, however, can make your code **more** difficult to follow. 'No more than three chained functions' is a good rule of thumb.
"""

from nose.tools.trivial import assert_equals


def test_idiomatic():
    book_info = ' The Three Musketeers: Alexandre Dumas'
    formatted_book_info = book_info.strip().upper().replace(':', ' by')

    assert_equals(formatted_book_info, 'THE THREE MUSKETEERS by ALEXANDRE DUMAS')

def test_harmful():
    book_info = ' The Three Musketeers: Alexandre Dumas'
    formatted_book_info = book_info.strip()
    formatted_book_info = formatted_book_info.upper()
    formatted_book_info = formatted_book_info.replace(':', ' by')


    assert_equals(formatted_book_info, 'THE THREE MUSKETEERS by ALEXANDRE DUMAS')
