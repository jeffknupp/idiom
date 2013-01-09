#!/usr/bin/env python

from distutils.core import setup

setup(name='Writing Idiomatic Python',
      version='1.0',
      description='Writing Idiomatic Python',
      author='Jeff Knupp',
      author_email='jeff@jeffknupp.com',
      url='http://www.jeffknupp.com',
      packages=['control_structures', 'formatting', 'functions', 'managing_resources', 'recipes',
                'organizing_your_code', 'working_with_data'],
      scripts=['generate.py'],
      )
