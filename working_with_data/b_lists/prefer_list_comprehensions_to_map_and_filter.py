"""
Prefer ``list comprehensions`` to the built-in ``map()`` and ``filter()`` functions.
Python is a language that has evolved over time. As such, it still has vestiges
of its past self lingering in the language proper. One example is the ``map``
and ``filter`` functions. While there *are* times when the use of these
functions is appropriate, almost all usage can (and **should**) be replaced by a
list comprehension. List comprehensions are both more concise and more readable,
a winning combination in my, erm..., book.
"""

def test_harmful():
    the_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    def is_odd(number):
        return number % 2 == 1

    odd_numbers = filter(is_odd, the_list)
    odd_numbers_times_two = list(map(lambda x: x * 2, odd_numbers))

    assert odd_numbers_times_two == [2, 6, 10, 14, 18]

def test_idiomatic():
    the_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    odd_numbers_times_two = [n * 2 for n in the_list if n % 2 == 1] 

    assert odd_numbers_times_two == [2, 6, 10, 14, 18]
