"""
Use ``modules`` for encapsulation where other languages would use Objects
While Python certainly supports Object Oriented programming, it does
not *require* it. Most experienced Python programmers (and programmers
in general using a language that facilitates it) use ``classes`` and
``polymorphism`` relatively sparingly. There are a number of reasons why.

Most data that would otherwise stored in a ``class`` can be represented
using the simple ``list``, ``dict``, and ``set`` types. Add to that
the fact Python has a wide variety of built in functions and standard
library modules optimized (both in design and implementation) to interact
with them. One can make a compelling case that classes should be used only
when neccessary and almost never at API boundaries.

In Java, classes are the basic unit of encapsulation. Each file represents a
Java class, regardless of whether that makes sense for the problem at hand.
If I have a handful of utility functions, into a "Utility" class they go!
If we don't intuitively understand what it means to be a "Utility" object, no
matter.  Of course, I exagerate, but the point is clear. Once one is forced
to make everything a class, it is easy to carry that notion over to other
programming languages.

In Python, groups of related functions and data are naturally encapsulated in
``modules``. If I'm using an MVC web framework to build "Chirp", I may have
a package named `chirp` with `model`, `view`, and `controller` modules.  If
"Chirp" is an especially ambitious project and the code base is large, those
modules could easily be ``packages`` themselves. The `controller` package
may have a `persistance` module and a `processing` module.  Neither of those
need be related in any way other than the sense that they intuitively belong
under `controller`.

If all of those modules became classes, interoperability immediately becomes
an issue. We must carefully and precisely determine the methods we will
expose publicly, how state will be updated, and the way in which our class
supports testing. And instead of a ``dict`` or ``list``, we have `Processing`
and `Persistance` objects we must write code to support.

Note that nothing in the description of "Chirp" necessitates the use of any
classes. Simple ``import`` statements make code sharing and encapsulation
easy. Passing state explicitly as arguments to functions keeps everything
loosely coupled. And it becomes far easier to recieve, process, and
transform data flowing through our system.

To be sure, classes may be a cleaner or more natural way to represent some
"things". In many instances, ``Object Oriented Programming`` is a handy
paradigm.  Just don't make it the *only* paradigm you use.
"""
