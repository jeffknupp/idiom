"""
Make use of negative indexes
While you may use the index operator (`e.g. list[x]`) often while working 
with lists and strings, you may not be aware that negative indices are perfectly
acceptable. Rather than counting from the beginning of a list, negative
indexes count backwards starting at the end of a list. Note that this works for
slices as well.
"""

def test_harmful():
    def get_suffix(word):
        word_length = len(word)
        return word[word_length - 2:]

    assert get_suffix('warped') == 'ed'

def test_idiomatic():
    def get_suffix(word):
        return word[-2:]

    assert get_suffix('warped') == 'ed'
