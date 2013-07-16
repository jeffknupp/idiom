"""
Use a `tuple` to return multiple values from a function
Oftentimes, it's necessary or desirable to return multiple values from a single
function. I've seen a good amount of Python code written by novices that twists
itself into knots trying to get around the incorrect assumption that a function
can only return one logical value. While it's true that only one *object* can be
returned from a function, that object may contain multiple logical values. A
`tuple` is ideally suited to be used as a way to return multiple values from a
function.

This is one of those patterns you'll see all the time when reading Python code
in the standard library or third-party packages. It's also an idiom that sounds
obvious when you hear or see it, but is not something those new to the language
typically divine on their own.
"""

def test_harmful():
    """
    >>> test_harmful()
    Statistics:
        Mean: 20.0
        Median: 20
        Mode: 20
    """
    from collections import Counter

    STATS_FORMAT = """Statistics:
    Mean: {mean}
    Median: {median}
    Mode: {mode}"""

    def calculate_mean(value_list):
        return float(sum(value_list) / len(value_list))

    def calculate_median(value_list):
        return value_list[int(len(value_list) / 2)]

    def calculate_mode(value_list):
        return Counter(value_list).most_common(1)[0][0]

    values = [10, 20, 20, 30]
    mean = calculate_mean(values)
    median = calculate_median(values)
    mode = calculate_mode(values)

    print(STATS_FORMAT.format(mean=mean, median=median,
            mode=mode))

def test_idiomatic():
    """
    >>> test_idiomatic()
    Statistics:
        Mean: 20.0
        Median: 20
        Mode: 20
    """
    from collections import Counter

    STATS_FORMAT = """Statistics:
    Mean: {mean}
    Median: {median}
    Mode: {mode}"""

    def calculate_staistics(value_list):
        mean = float(sum(value_list) / len(value_list))
        median = value_list[int(len(value_list) / 2)]
        mode = Counter(value_list).most_common(1)[0][0]
        return (mean, median, mode)

    (mean, median, mode) = calculate_staistics([10, 20, 20, 30])
    print(STATS_FORMAT.format(mean=mean, median=median, mode=mode))
