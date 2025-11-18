# Name : Krishna Gopal Lodhi
# Section : CY A
# Enrollment : 0157CY231056


users = {}
logged_user = ''
logged = False

def register():
    global users
    username = input("Enter username: ")
    if username in users:
        print("Username already exists!")
    else:
        password = input("Enter password: ")
        name = input("Enter full name: ")
        users[username] = {'password': password, 'name': name}
        print("Registration successful!")
    main()

def login():
    global logged, logged_user
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username in users and users[username]['password'] == password:
        logged = True
        logged_user = username
        print(f"Welcome, {users[username]['name']}!")
    else:
        print("Invalid credentials!")
    main()

def show_profile():
    if not logged:
        print("Please login first!")
    else:
        print(f"Username: {logged_user}")
        print(f"Name: {users[logged_user]['name']}")
    main()

def update_profile():
    global users
    if not logged:
        print("Please login first!")
    else:
        new_name = input("Enter new name: ")
        users[logged_user]['name'] = new_name
        print("Profile updated successfully!")
    main()

def logout():
    global logged, logged_user
    if logged:
        print(f"Goodbye, {users[logged_user]['name']}!")
        logged = False
        logged_user = ''
    else:
        print("No user is logged in.")
    main()

def terminate():
    print("Goodbye!")
    exit()

def main():
    print("\n=== Welcome to LNCT ===")
    response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit

        Select option (1/2/3/4/5/6/7): ''')

    if response == '1':
        register()
    elif response == '2':
        login()
    elif response == '3':
        show_profile()
    elif response == '4':
        update_profile()
    elif response == '5':
        logout()
    elif response == '6':
        main()
    elif response == '7':
        terminate()
    else:
        print("Invalid choice, please try again.")
        main()

main()