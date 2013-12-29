"""
Use ``all`` to determine if all elements of an ``iterable`` have a certain property.
Like ``sum``, ``all`` is frequently re-invented by Python novices. It's a
built-in function that takes an iterable and returns True if bool(element) is True
for all elements.

"""

the_list = [1, 2, 3, 0]

def test_harmful():
    def contains_zero(iterable):
        for e in iterable:
            if e == 0:
                return True

        return False

    assert contains_zero(the_list) == True

def test_idiomatic():
    def contains_zero(iterable):
        # 0 is "Falsy," so this works
        return not all(iterable)

    assert contains_zero(the_list) == True
