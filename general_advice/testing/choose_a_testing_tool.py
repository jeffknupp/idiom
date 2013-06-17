"""Use an automated testing tool; it doesn't matter which one
Having automated tests is important for a variety of reasons (some of which are
discussed in detail later in this chapter). Developers who haven't used
automated testing tools often spend a great deal of time worrying about which tool to
use. This is understandable, but usually not an issue. What *is* important is
that you *actually use an automated testing tool (any of them)* and learn its functionality.

For most, the standard library's `unittest` module will be sufficient. It's a fully
featured and reasonably user-friendly testing framework modeled after JUnit.
Most of Python's standard library is tested using `unittest`, so it is quite
capable of testing reasonably large and complex projects. Among other things, it
includes:

* Automated test discovery
* Object-oriented resources for creating test cases and test suites 
* An easy to use command line interface
* Ability to selectively enable/disable a subset of tests

If you find the `unittest` module lacking in functionality or writing test code
not as intuitive as you'd like, there are a number of third-party tools
available. The two most popular are `nose` and `py.test`, both freely available
on PyPI. Both are actively maintained and extend the functionality offered by
`unittest`. 

If you decide to use one of them, choosing which is largely a matter of support
for the functionality required by your project. Otherwise, it's mostly a matter 
of taste regarding the style of test code each packaged supports. This book, for 
example, has used both tools at various points of its development, switching 
based on changing test requirements.

When you do make a decision, even if it's to use the `unittest` module,
familiarize yourself with all of the capabilities of the tool you chose.
Each have a long list of useful features. The more you take advantage of these
features, the less time you'll spend inadvertently implementing a feature which
you weren't aware the tool you use already supports.
"""
