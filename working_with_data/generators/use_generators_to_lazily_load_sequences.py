"""
Use a ``generator`` to lazily load infinite sequences

Often, it's useful to provide a way to iterate over a ``sequence`` that's
essentially infinite. Other times, you need to provide an interface
to a ``sequence`` that's incredibly expensive to calculate, and
you don't want your user sitting on their hands waiting for you to
finish building a list.

In both cases, ``generator``s are your friend. A ``generator`` is a special
type of coroutine which returns an ``iterable``.  The state of the
``generator`` is saved, so that the next call into the ``generator`` continues
where it left off. In the examples below, we'll see how to
use a ``generator`` to help in each of the cases mentioned above.
"""


class ImaginaryTwitterAPI:

    def __init__(self):
        self.count = 0

    def can_get_stream_data(self, keyword):
        if keyword:
            return self.count < 3

    def get_stream(self, keyword):
        if keyword:
            self.count += 1
            return [self.count]


def process_tweet(tweet):
    pass


def first_incredibly_long_calculation(data):
    return data + 1

second_incredibly_long_calculation = first_incredibly_long_calculation
third_incredibly_long_calculation = first_incredibly_long_calculation
got_stop_signal = True


def test_harmful():

    def get_twitter_stream_for_keyword(keyword):
        """Get's the 'live stream', but only at the moment
        the function is initially called. To get more entries,
        the client code needs to keep calling
        'get_twitter_livestream_for_user'. Not ideal.
        """

        imaginary_twitter_api = ImaginaryTwitterAPI()
        if imaginary_twitter_api.can_get_stream_data(keyword):
            return imaginary_twitter_api.get_stream(keyword)

    current_stream = get_twitter_stream_for_keyword('#jeffknupp')
    for tweet in current_stream:
        process_tweet(tweet)

    # Uh, I want to keep showing tweets until the program is quit.
    # What do I do now? Just keep calling 
    # get_twitter_stream_for_keyword?  That seems stupid.

    def get_list_of_incredibly_complex_calculation_results(data):
        return [first_incredibly_long_calculation(data),
                second_incredibly_long_calculation(data),
                third_incredibly_long_calculation(data),
                ]

    assert list(get_twitter_stream_for_keyword('jeffknupp')) == [1]
    assert list(get_list_of_incredibly_complex_calculation_results(1)) == [2, 2, 2]


def test_idiomatic():

    def get_twitter_stream_for_keyword(keyword):
        """Now, 'get_twitter_stream_for_keyword' is a generator
        and will continue to generate Iterable pieces of data
        one at a time until 'can_get_stream_data(user)' is
        False (which may be never).

        """

        imaginary_twitter_api = ImaginaryTwitterAPI()
        while imaginary_twitter_api.can_get_stream_data(keyword):
            yield imaginary_twitter_api.get_stream(keyword)

    # Because it's a generator, I can sit in this loop until
    # the client wants to break out
    for tweet in get_twitter_stream_for_keyword('#jeffknupp'):
        if got_stop_signal:
            break
        process_tweet(tweet)

    def get_list_of_incredibly_complex_calculation_results(data):
        """A simple example to be sure, but now when the client 
        code iterates over the call to
        'get_list_of_incredibly_complex_calculation_results', 
        we only do as much work as necessary to generate the 
        current item.

        """
        yield first_incredibly_long_calculation(data)
        yield second_incredibly_long_calculation(data)
        yield third_incredibly_long_calculation(data)

    assert list(get_list_of_incredibly_complex_calculation_results(1)) == [2, 2, 2]
    assert list(get_twitter_stream_for_keyword('jeffknupp')) == [[1], [2], [3]]
