"""
Use a ``try`` block to determine if a package is available
When writing libraries, one often needs to determine if a certain package is
available on a user's machine. If it is, it is imported and used. If not, a
fallback package must be used.

The idiomatic way to perform this check is through the use of a
``try``/``except`` block. If an exception is raised, the package does not exist
and the fallback package should be imported. If the import succeeds, it is imported
using ``as`` with some name that will be used regardless of whether the target 
package or backup package is used. See the example for more details.

"""

def test_harmful():
    import cProfile
    # Uh-oh! The user doesn't have cProfile installed! Raise an exception
    # here...
    print(cProfile.__all__)

def test_idiomatic():
    try:
        import cProfile as profiler
    except:
        import profile as profiler
    print(profiler.__all__)
