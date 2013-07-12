"""
Use ``*args`` and ``**kwargs`` to accept arbitrary arguments
Oftentimes, functions need to accept an arbitrary list of
``positional parameters`` and/or ``keyword parameters``, use a subset of
them, and forward the rest to another function. Using ``*args`` and ``**kwargs``
as parameters allows a function to accept an arbitrary list of positional and
keyword arguments, respectively.

The idiom is also useful when maintaining backwards compatibility in an API.
If our function accepts arbitrary arguments, we are free to add new arguments
in a new version while not breaking existing code using fewer arguments. As
long as everything is properly documented, the "actual" parameters of a
function are not of much consequence.

Of course, that's not to say that we should simply stop using named parameters
in functions. Indeed, this should be our default. There are, however, a number of
situations where the use of `*args` and `**kwargs` is useful or necessary.
"""


new_function = list


def test_harmful():

    def make_api_call(foo, bar, baz):
        if baz in ('Unicorn', 'Oven', 'New York'):
            return foo(bar)
        else:
            return bar(foo)

    # I need to add another parameter to `make_api_call`
    # without breaking everyone's existing code.
    # I have two options...

    def so_many_options():
        # I can tack on new parameters, but only if I make
        # all of them optional...
        def make_api_call(foo, bar, baz, qux=None, foo_polarity=None,
                          baz_coefficient=None, quux_capacitor=None,
                          bar_has_hopped=None, true=None, false=None,
                          file_not_found=None):
            # ... and so on ad infinitum
            return file_not_found

    def version_graveyard():
        # ... or I can create a new function each time the signature
        # changes.
        def make_api_call_v2(foo, bar, baz, qux):
            return make_api_call(foo, bar, baz) - qux

        def make_api_call_v3(foo, bar, baz, qux, foo_polarity):
            if foo_polarity != 'reversed':
                return make_api_call_v2(foo, bar, baz, qux)
            return None

        def make_api_call_v4(
                foo, bar, baz, qux, foo_polarity, baz_coefficient):
            return make_api_call_v3(
                foo, bar, baz, qux, foo_polarity) * baz_coefficient

        def make_api_call_v5(
                foo, bar, baz, qux, foo_polarity,
                baz_coefficient, quux_capacitor):
            # I don't need 'foo', 'bar', or 'baz' anymore, but I have to
            # keep supporting them...
            return baz_coefficient * quux_capacitor

        def make_api_call_v6(
                foo, bar, baz, qux, foo_polarity, baz_coefficient,
                quux_capacitor, bar_has_hopped):
            if bar_has_hopped:
                baz_coefficient *= -1
            return make_api_call_v5(foo, bar, baz, qux,
                                    foo_polarity, baz_coefficient,
                                    quux_capacitor)

        def make_api_call_v7(
                foo, bar, baz, qux, foo_polarity, baz_coefficient,
                quux_capacitor, bar_has_hopped, true):
            return true

        def make_api_call_v8(
                foo, bar, baz, qux, foo_polarity, baz_coefficient,
                quux_capacitor, bar_has_hopped, true, false):
            return false

        def make_api_call_v9(
                foo, bar, baz, qux, foo_polarity, baz_coefficient,
                quux_capacitor, bar_has_hopped,
                true, false, file_not_found):
            return file_not_found


def test_idiomatic():
    def make_api_call(foo, bar, baz):
        if baz in ('Unicorn', 'Oven', 'New York'):
            return foo(bar)
        else:
            return bar(foo)

    # I need to add another parameter to `make_api_call`
    # without breaking everyone's existing code.
    # Easy...

    def new_hotness():
        def make_api_call(foo, bar, baz, *args, **kwargs):
            # Now I can accept any type and number of arguments
            # without worrying about breaking existing code.
            baz_coefficient = kwargs['the_baz']

            # I can even forward my args to a different function without
            # knowing their contents!
            return baz_coefficient in new_function(args)
