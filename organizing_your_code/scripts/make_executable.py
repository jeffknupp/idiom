"""
Make your Python scripts directly executable
Often, a Python file is always going to be used as a script, and typing "python
<script_name>" is somewhat verbose. It would be nice if we could just run
"<script_name>" which would somehow know to invoke itself with the Python
interpreter. On Windows, this happens automatically as `.py` files are
associated with the interpreter.
On BSD-like systems (read: Linux and OS X), by making the line
`#! /usr/bin/env python` the first line, the script can be executed directly.
Before you do so, however, make sure the file itself is executable. You can make
a script executable via the command `chmod +x <script_name>`. For Django
developers, this is especially salient, as the `manage.py` file can be executed
directly instead of typing "python manage.py <lots of other stuff>".

"""
