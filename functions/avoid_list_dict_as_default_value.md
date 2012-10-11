####Avoid using immutable values that keep state as default parameters to functions
Though this is explicity mentioned in the Python tutorial, it nevertheless suprises even experienced developers. In short: prefer ```names=None``` to ```names=[]``` for default parameters to functions. Below is the Python Tutorial's treatment of the issue.
