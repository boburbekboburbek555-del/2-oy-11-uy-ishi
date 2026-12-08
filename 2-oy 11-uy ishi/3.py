users = ("ali", "vali", "sardor", "jasur", "aziz")

new_users = ()
for user in users:
    new_users += (user.capitalize(),)

print(new_users)
