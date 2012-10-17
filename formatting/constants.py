"""
####Use all uppercase when declaring global constant values
To distinguish constants defined at the module level (or global in a single script) from imported names, use all uppercase letters.
"""


def test_idiomatic():
    """
    >>> test_idiomatic()
    The process was up 100% of the day
    """
    SECONDS_IN_A_DAY = 60 * 60 * 24
    # ...
    def display_uptime(uptime_in_seconds):
        percentage_run_time = (uptime_in_seconds/SECONDS_IN_A_DAY) * 100
        # "Clearly SECONDS_IN_A_DAY is a constant defined elsewhere in this module."

        print ('The process was up {percent}% of the day'.format(percent=int(percentage_run_time)))

    # ...
    uptime_in_seconds = 60 * 60 * 24
    display_uptime(uptime_in_seconds)

def test_harmful():
    """
    >>> test_idiomatic()
    The process was up 100% of the day
    """
    seconds_in_a_day = 60 * 60 * 24
    # ...
    def display_uptime(uptime_in_seconds):
        percentage_run_time = (uptime_in_seconds/SECONDS_IN_A_DAY) * 100
        # "Huh!? Where did seconds_in_a_day come from?"

        print ('The process was up {percent}% of the day'.format(percent=int(percentage_run_time)))
    # ...
    uptime_in_seconds = 60 * 60 * 24
    display_uptime(uptime_in_seconds)
