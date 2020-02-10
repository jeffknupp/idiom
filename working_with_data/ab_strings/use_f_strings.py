"""
Prefer ``f-strings`` when formatting strings
There are three general ways of formatting strings (that is, creating a
``string`` that is a mix of hard-coded strings and ``string`` variables).
Easily the worst approach is to use the ``+`` operator to concatenate a
mix of static strings and variables. Using "old-style" string formatting
is slightly better. It makes use of a format string and the ``\%`` operator to
fill in values, much like `printf` does in other languages.

The clearest and most idiomatic way to format strings is to use the ``format``
function. Like old-style formatting, it takes a format string and replaces
placeholders with values. The similarities end there, though. With the
``format`` function, we can use named placeholders, access their attributes,
and control padding and string width, among a number of other things. The
``format`` function makes string formatting clean and concise.
"""


