"""
####Chain functions to make a simple series of transformations more clear
When applying a simple sequence of transformations on some datum, *chaining* the calls in a single expression is often more clear than creating a temporary variable for each step of the transformation. Too much chaining, however, can make your code **more** difficult to follow. 'No more than three chained functions' is a good rule of thumb.
"""

def test_idiomatic():
    """
    >>> test_idiomatic()
    THE THREE MUSKETEERS by ALEXANDRE DUMAS
    """
    book_info = ' The Three Musketeers: Alexandre Dumas'
    formatted_book_info = book_info.strip().upper().replace(':', ' by')
    print (formatted_book_info)


def test_harmful():
    """
    >>> test_idiomatic()
    THE THREE MUSKETEERS by ALEXANDRE DUMAS
    """
    book_info = ' The Three Musketeers: Alexandre Dumas'
    formatted_book_info = book_info.strip()
    formatted_book_info = formatted_book_info.upper()
    formatted_book_info = formatted_book_info.replace(':', ' by')
    print (formatted_book_info)
