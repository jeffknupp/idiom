####Use 'else' to execute code after a 'for' loop concludes
Though not used often, Python's ```for``` loop can include an ```else``` clause.
The ```else``` clause is executed after the iterator is exhausted, unless the
loop was ended prematurely due to a ```break``` statement. This allows you to
check for a condition in a ```for``` loop, ```break``` if the condition holds
for an element, ```else``` take some action if the condition did not hold for
any of the elements being looped over. This obviates the need for conditional
flags in a loop solely used to determine if some condition held.

######Harmful

    #!py
    some_user_is_missing_email_address = False
    for user in get_all_users():
        if is_missing_email_address(user):
            some_user_is_missing_email_address = True
        print(user_info(user))

    if some_user_is_missing_email_address:
