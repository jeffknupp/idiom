def test():
    """
    >>> test()
    Checking Larry
    All email addresses are valid!
    Checking Moe
    Has a malformed email address!
    Checking Curly
    All email addresses are valid!
    """
    class User():
        def __init__(self, name, email_list):
            self.name = name
            self.email = email_list

        def get_all_email_addresses(self):
            return self.email

        def __str__(self):
            return self.name

    def get_all_users():
        return [User('Larry', ['larry@gmail.com']),
                User('Moe', ['moe@gmail.com', 'larry@badmail.net']),
                User('Curly', ['curly@gmail.com']) ]

    def email_is_malformed(email_address):
        return 'badmail' in email_address


    for user in get_all_users():
        has_malformed_email_address = False
        print ('Checking {}'.format(user))
        for email_address in user.get_all_email_addresses():
            if email_is_malformed(email_address):
                has_malformed_email_address = True
                print ('Has a malformed email address!')
                break
        if has_malformed_email_address == False:
            print ('All email addresses are valid!')
