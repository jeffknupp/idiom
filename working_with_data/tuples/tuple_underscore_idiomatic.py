(name, age, _, _) = get_user_info(user)
if age > 21:
    print ('{name} can drink!').format(name=name)
# "Clearly, only name and age are interesting"
