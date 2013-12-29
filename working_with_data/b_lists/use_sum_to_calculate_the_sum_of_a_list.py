"""
Use the built-in function ``sum`` to calculate the sum of a list of values
This may seem like a surprising idiom to those who use ``sum`` regularly. What
would be more surprising is how often novice Python developers re-invent the
``sum`` function. If a function is built-in, it's usually best to use it 
rather than rolling your own version.

"""

def test_harmful():
    the_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    the_sum = 0
    for element in the_list:
        the_sum += element

    assert the_sum == 55

def test_idiomatic():
    the_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    the_sum = sum(the_list)
    assert the_sum == 55
