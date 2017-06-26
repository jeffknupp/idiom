"""
Use sets to determine if two lists share any common values
Though touched on in the idiom "Make use of mathematical set operations", the ``&`` set operator gracefully solves a
very common task: given two lists, do *any* of the elements in the first list appear in the second? At first glance,
this sounds like a one-liner, possibly using ``any()`` (in fact, it *can* be done this way using a list comprehension,
but it's quite awkward). It turns out to be a bit more tricky, and you're forced to write a loop over the items in the first list and check if they exist in the second. By converting each list to a set, however, you can use the ``&`` operator to give you the *union* of the two lists (now, the two sets). The result is all the elements they share in common. If all you care about is if *any* element appears in both lists, you can use the truthiness of a nonempty list to create a clear and concise conditional statement.
"""



def test_harmful():
    list_one = ['Manny', 'Moe', 'Jack']
    list_two = ['Larry', 'Moe', 'Curly']

    def has_duplicate(list_one, list_two):
        duplicate_name = False
        for name in list_one:
            if name in list_two:
                duplicate_name = True
        return duplicate_name

    assert has_duplicate(list_one, list_two)

def test_idiomatic():
    list_one = ['Manny', 'Moe', 'Jack']
    list_two = ['Larry', 'Moe', 'Curly']

    def has_duplicate(list_one, list_two):
        return set(list_one) & set(list_two)

    assert has_duplicate(list_one, list_two)
