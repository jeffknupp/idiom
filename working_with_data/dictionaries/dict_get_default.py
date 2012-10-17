"""
####Use the 'default' parameter of dict.get() to provide default values
Often overlooked in the ```get()``` definition is the ```default``` parameter. Without using ```default``` (or the ```collections.defaultdict``` class), your code will be littered with confusing if statements. Remember, strive for clarity.
"""

from nose.tools.trivial import assert_equals

configuration = dict()

def test_idiomatic():
    log_severity = configuration.get('severity', 'Info')

    assert_equals(log_severity, 'Info')


def test_harmful():
    log_severity = None
    if 'severity' in configuration:
        log_severity = configuration['severity']
    else:
        log_severity = 'Info'

    assert_equals(log_severity, 'Info')
