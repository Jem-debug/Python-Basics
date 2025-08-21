username = ["Jem123","Mej123","pogi456","nousername","blabla_gaming"]
password = ["jem","mej","pogiit","wala","jejemon"]

username_search = input("Find your username: ")

# Assume not found
username_founded = False
password_is_correct = False

for user, pwd in zip(username, password):
    if username_search == user:
        username_founded = True
        password_input = input("What is your password: ")
        if password_input == pwd:
            password_is_correct = True
        break

if not username_founded:
    print(f"{username_search} does not exist.")
elif not password_is_correct:
    print("Password is incorrect.")
else:
    print(f"Welcome, {username_search}!")
