seconds_in_a_day = 60 * 60 * 24
# ...
def display_uptime(uptime_in_seconds):
    percentage_run_time = uptime_in_seconds/seconds_in_a_day
    # "Huh!? Where did seconds_in_a_day come from?"

    print ('The process was up {percent}% of the day'.format(percent=percentage_run_time))
