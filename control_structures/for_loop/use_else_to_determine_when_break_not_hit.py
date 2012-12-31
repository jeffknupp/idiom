"""
Use 'else' to execute code after a 'for' loop concludes
Though not used often, Python's ```for``` loop can include an ```else``` clause.  The ```else``` clause is executed after the iterator is exhausted, unless the loop was ended prematurely due to a ```break``` statement. This allows you to check for a condition in a ```for``` loop, ```break``` if the condition holds for an element, ```else``` take some action if the condition did not hold for any of the elements being looped over. This obviates the need for conditional flags in a loop solely used to determine if some condition held.

In the scenario below, we are running a report to check if any of the email addresses our users registered are malformed (users can register multiple addresses). The idiomatic version is more concise thanks to not having to deal with the ```has_malformed_email_address``` flag. What's more, *even if another programmer wasn't familiar with the ```for ... else``` idiom, our code is clear enough to teach them.*
"""

from nose.tools.trivial import assert_equals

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
            User('Curly', ['curly@gmail.com'])]

def email_is_malformed(email_address):
    return 'badmail' in email_address

def test_idiomatic():
    """
    >>> test_idiomatic()
    Checking Larry
    All email addresses are valid!
    Checking Moe
    Has a malformed email address!
    Checking Curly
    All email addresses are valid!
    """
    for user in get_all_users():
        print ('Checking {}'.format(user))
        for email_address in user.get_all_email_addresses():
            if email_is_malformed(email_address):
                print ('Has a malformed email address!')
                break
        else:
            print ('All email addresses are valid!')

def test_harmful():
    """
    >>> test_harmful()
    Checking Larry
    All email addresses are valid!
    Checking Moe
    Has a malformed email address!
    Checking Curly
    All email addresses are valid!
    """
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
