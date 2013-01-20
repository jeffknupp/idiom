"""
Use the ``default`` parameter of ``dict.get`` to provide default values
Often overlooked in the definition of ``dict.get`` is the ``default`` parameter.
Without using ``default`` (or the ``collections.defaultdict`` class), your
code will be littered with confusing `if` statements. Remember, strive for clarity.
"""

configuration = dict()


def test_harmful():
    log_severity = None
    if 'severity' in configuration:
        log_severity = configuration['severity']
    else:
        log_severity = 'Info'

    assert log_severity == 'Info'


def test_idiomatic():
    log_severity = configuration.get('severity', 'Info')

    assert log_severity == 'Info'
