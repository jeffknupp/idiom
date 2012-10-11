SECONDS_IN_A_DAY = 60 * 60 * 24
# ...
def display_uptime(uptime_in_seconds):
    percentage_run_time = uptime_in_seconds/SECONDS_IN_A_DAY
    # "Clearly SECONDS_IN_A_DAY is a constant defined elsewhere in this module."

    print ('The process was up {percent}% of the day'.format(percent=percentage_run_time))
