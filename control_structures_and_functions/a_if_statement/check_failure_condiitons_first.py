"""
Use if statements to return early on error conditions
If you're writing code in a function that needs to see if one or more error condiitons holds and, if so, return from the
function, there are two ways to structure your code. The first is the more intuitive while writing code: check for the
_absence_ of error conditions, then run the "normal path" code (often you'll see one or more `else` blocks below the
"normal path" handling whichever error condition was present. The second turns this on its head: check for the
_presence_ of error conditions (one at a time), and handle them immediately. The "normal path" code in this case is at
the "bottom", after the checks for error conditions.

I say the former format is more intuitive because, as programmers, we tend to focus on the operation we're trying to
complete, i.e. the normal path. We instinctively want to get to that code as soon as possible. However, for _readers_ of
the code, the latter is vastly more comprehensible (especially if used consistently). As we'll see in the example, 
it avoids some ugly `if-elif-else` nesting. More importantly, though, is it means that *the normal path code is always
at the outermost level of indentation*. This is a huge readability win because a reader of the code is free to 
mentally jump over all of the error checks and go directly to the meat of the code block (the example will make this more clear).

"""


def test_harmful():
    ##!def process_login_form(request):
    ##!    if request.form.get('username') and request.form.get('password'):
    ##!        if captcha_displayed(request) and captcha_passed(request):
    ##!            if authenticate_user(request.form['username'], request.form['password']):
    ##!                current_user.login()
    ##!                return redirect(HOME_PAGE)
    ##!            else:
    ##!                return 'Unable to authenticate with provided username and password', 403
    ##!        else:
    ##!            if captcha_displayed(requet):
    ##!                return 'Captcha entry failed. Please resubmit', 403
    ##!    else:
    ##!        return 'Missing username or password. Both are required', 400
    
    assert True


def test_idiomatic():
    ##!def process_login_form(request):
    ##!    if 'username' not in request.form:
    ##!        return 'Please enter a value for username', 400
    ##!    if 'password' not in request.form:
    ##!        return 'Please enter a value for password', 400
    ##!    if captcha_displayed(request) and not captcha_passed(request):
    ##!        return 'Captcha entry failed. Please resubmit', 403
    ##!    if not authenticate_user(request.form['username'], request.form['password']):
    ##!        return 'Unable to authenticate with provided username and password', 403

    ##!    current_user.login()
    ##!    return redirect(HOME_PAGE)

    assert True
