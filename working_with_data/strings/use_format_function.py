"""
Prefer the ``format`` function for formatting strings
There are three general ways of formatting strings (that is, creating a
``string`` that is a mix of hard-coded strings and ``string`` variables).
Easily the worst approach is to use the ``+`` operator to concatenate a
mix of static strings and variables. Using "old-style" string formatting
is slightly better. It makes use of a format string and the ``%`` operator to
fill in values, much like `printf` does in other languages.

The clearest and most idiomatic way to format strings is to use the ``format``
function. Like old-style formatting, it takes a format string and replaces
placeholders with values. The similarities end there, though. With the
``format`` function, we can use named placeholders, access their attributes,
and control padding and string width, among a number of other things. The
``format`` function makes string formatting clean and concise.
"""

class Foo():
    pass

jeff = Foo()

jeff.name = 'Jeff'
jeff.age = 30
jeff.sex = 'M'


def test_harmful():

    def get_formatted_user_info_worst(user):
        # Tedious to type and prone to conversion errors
        return 'Name: ' + user.name + ', Age: ' + \
                str(user.age) + ', Sex: ' + user.sex

    def get_formatted_user_info_slightly_better(user):
        # No visible connection between the format string placeholders
        # and values to use. Also, why do I have to know the type?
        # Don't these types all have __str__ functions?
        return 'Name: %s, Age: %i, Sex: %c' % (
            user.name, user.age, user.sex)

    assert get_formatted_user_info_worst(jeff) == 'Name: Jeff, Age: 30, Sex: M'
    assert get_formatted_user_info_slightly_better(jeff) == 'Name: Jeff, Age: 30, Sex: M'

def test_idiomatic():

    def get_formatted_user_info(user):
        # Clear and concise. At a glance I can tell exactly what 
        # the output should be. Note: this string could be returned
        # directly, but the string itself is too long to fit on the
        # page.
        output = 'Name: {user.name}, Age: {user.age}'
        ', Sex: {user.sex}'.format(user=user)
        return output

    assert get_formatted_user_info(jeff) == 'Name: Jeff, Age: 30, Sex: M'
