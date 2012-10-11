####Use Context Managers to ensure resources are properly managed
Similar to the RAII principle in languages like C++ and D, context managers
(objects meant to be used with the ```with``` statement) can make resource
management both safer and more explicit. The canonical example is file IO.

