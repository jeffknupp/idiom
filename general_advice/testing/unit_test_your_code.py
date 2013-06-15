"""Use unit tests to aid in refactoring
Python is a terse and straightforward language to program in. Python developers
are accustomed to getting results quickly without the need to give much thought
to the organization of code. This is great for rapid prototyping
and short scripts, but any non-trivial piece of software will likely be
*refactored* many times throughout its lifetime. To *refactor* code is to
restructure it without changing its observable behavior. Refactoring is a
deep topic outside the scope of this book, but it's likely something you'll find
yourself doing often.

As you're making changes, though, how do you know if you've inadvertently broken 
something? And how do you know which portion of code is responsible for the
bug? Automated unit testing is your canary in the mine shaft of refactoring.
It's an early warning system that lets you know something has gone wrong. 
Catching bugs quickly is important; the sooner you catch a bug, the easier it is 
to fix.

A unit test is different from other types of tests in that it tests small
portions of code in isolation. Unit tests may be written against functions,
classes, or entire modules, but they test the behavior of the code in question
and no more. Thus, if the code makes database queries or network connections,
these are simulated in a controlled way using *mocking*. The goal is to be
absolutely sure that, if a test fails, it's because of the code being tested and
not due to some unrelated code or resource.

most issues in software development, however, there is no silver bullet. There
is much bike-shedding surrounding testing software, but don't let that turn you
off. The key takeaway is this: The most important thing is that **you actually
*do* perform automated testing. The details of *how* are far less important.

You may be thinking, "I manually test all my code and that works for me. Why invest
the effort in setting up *automated* testing?" There are a number of reasons
automated testing is important, but two are particularly important when it comes
to Python code: to aid refactoring and to help other developers contribute to
your code.


