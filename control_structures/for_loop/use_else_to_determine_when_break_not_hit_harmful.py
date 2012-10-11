for user in get_all_users():
    has_malformed_email_address = False
    for email_address in user.get_all_email_addresses():
        print ('Checking {}'.format(user))
        if email_is_malformed(email_address):
            has_malformed_email_address = True
            print ('Has a malformed email address!')
            break
    if has_malformed_email_address == False:
        print ('All email addresses are valid!')
