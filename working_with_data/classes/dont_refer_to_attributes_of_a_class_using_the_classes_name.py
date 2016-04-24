"""
Always use ``self`` or a ``@classmethod`` when referring to a class's attributes
When defining a class, it's often useful to define class-level attributes (i.e. attributes that do not require an instance of the class
to be referred to). For example, it's common for ORM's like SQLAlchemy to require model classes to define a
`__tablename__` attribute. Given a `Blog` model class, the value of `__tablename__` may be `blog`. If you need to refer
to `__tablename__` from within a `Blog` method, avoid writing `Blog.__tablename__`. Doing so can create
problems in derived classes.

If you were to create a `table_name(self)` method on the `Blog` class and returned `Blog.__tablename__`, calling the
method on any class derived from `Blog` would return `blog` rather than the derived class's `__tablename__`. The issue
is that the method explictly refers to the `Blog` class, when what is really desired is "the value of `__tablename__`
for the current class." There are two ways to fix this issue, and which one to use depends on what else is going on in
the method.

If, like in the `table_name(self)` example above, no instance attribute (i.e. one that's attached to `self` in the
`Blog` class) are used in the method. Such methods are more properly defined as a ``classmethod``, using the decorator
of the same name. The method would be rewritten as:

    @classmethod
    def table_name(cls):
        return cls.__tablename__

Now, if a derived class calls `table_name`, the `cls` parameter is set to the derived class, rather than `Blog`.

If the method **does** refer to `self`, simply refert to the attribute using `self` rather than the class name, as in
`self.__tablename__`.
"""

def test_harmful():
    class Blog():
        __tablename__ = 'blog'

        def table_name(self):
            return Blog.__tablename__

    class DerivedBlog(Blog):
        __tablename__ = 'derived_blog'

    b = DerivedBlog()
    print(b.table_name()) # prints 'blog'

    assert b.table_name() == 'blog'

def test_idiomatic():
    class Blog():
        __tablename__ = 'blog'

        def table_name(self):
            return self.__tablename__

        @classmethod
        def other_table_name(cls):
            return cls.__tablename__

    class DerivedBlog(Blog):
        __tablename__ = 'derived_blog'

    b = DerivedBlog()
    print(b.table_name()) # prints 'derived_blog'

    assert b.table_name() == 'derived_blog'
    assert b.other_table_name() == 'derived_blog'
