####Use all uppercase when declaring global constant values
To distinguish constants defined at the module level (or global in a single
script) from imported names, use all uppercase letters.

######Harmful

    #!py
    seconds_in_a_day = 60 * 60 * 24
    # ...
    def display_uptime(uptime_in_seconds):
        percentage_run_time = uptime_in_seconds/seconds_in_a_day 
        # "Huh!? Where did seconds_in_a_day come from?"

        print ('The process was up {percent}% of the day'.format(percent=percentage_run_time))

######Idiomatic

    #!py
    SECONDS_IN_A_DAY = 60 * 60 * 24
    # ...
    def display_uptime(uptime_in_seconds):
        percentage_run_time = uptime_in_seconds/SECONDS_IN_A_DAY 
        # "Clearly SECONDS_IN_A_DAY is a constant defined elsewhere in this module."

        print ('The process was up {percent}% of the day'.format(percent=percentage_run_time))

