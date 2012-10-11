for user in get_all_users():
    for email_address in user.get_all_email_addresses():
        print ('Checking {}'.format(user))
        if email_is_malformed(email_address):
            print ('Has a malformed email address!')
            break
    else:
        print ('All email addresses are valid!')
