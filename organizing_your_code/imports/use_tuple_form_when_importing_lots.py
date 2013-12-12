"""
Use the ``tuples`` to organize a long list of modules to ``import``
When importing a large number of names from a particular module or 
package, the ``import`` statement can quickly get out of hand. 
Many developers simply create a second (or third, or fourth...) ``import``
statement from the same target with the additional names. 

A little-known usage of the ``import`` statement allows for a ``tuple``
of names to be imported to be used. The standard line-continuation rules
then apply. This makes it easy to logically group a long list of ``import``
targets.

"""

def test_harmful():
    ##! from django.db.models import AutoField, BigIntegerField, BooleanField, CharField
    ##! from django.db.models import CommaSeparatedIntegerField, DateField, DateTimeField
    pass ##X

def test_idiomatic():
    ##! from django.db.models import (AutoField, BigIntegerField, BooleanField,
    ##!         CharField, CommaSeparatedIntegerField, DateField, DateTimeField)
    pass ##X
