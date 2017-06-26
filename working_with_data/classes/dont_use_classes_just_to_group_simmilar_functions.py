"""
Don't use classes solely as a form of encapsulation
Novice and intermediate developers are prone to over-using classes. One common example is to create a class that simply
groups together loosely related functions in a given module, but doesn't actually have state or act as an API boundary.
Remember, in Python, the **module** is the unit of encapsulation. It may feel strange to, say, Java developers, but it
is perfectly valid (and preferred) to have a module full of "free functions" (not part of a class) and reference them
elsewhere through their module name.

If there are some functions you don't want to be exported, consider using `__all__` to define the list of names that
should be importable by other modules.
"""

def test_harmful():
    class StringUtils():

        def reverse(self, string):
            return reversed(string)

        def count_occurrences(self, string, key):
            return sum([1 for c in string if c == key])

        def is_palindrome(self, string):
            for index in range(len(string)//2):
                if string[index] != string[-index-1]:
                    return False
            return True

    assert True
    s = StringUtils()
    assert s.is_palindrome('madamimadam')

def test_idiomatic():

    def reverse(string):
        return reversed(string)

    def count_occurrences(string, key):
        return sum([1 for c in string if c == key])

    def is_palindrome(string):
        for index in range(len(string)//2):
            if string[index] != string[-index-1]:
                return False
        return True

    assert True
    assert is_palindrome('madamimadam')


