# Initialize global lists
active_users = []
disabled_users = []

def add_user():
    # We use global to modify the lists defined outside the function
    global active_users
    new_user = input("Enter user name: ").strip()
    if new_user:
        if new_user in active_users or new_user in disabled_users:
            print(f"Error: '{new_user}' already exists in the system.")
        else:
            active_users.append(new_user)
            print(f"'{new_user}' account registered.")
    else:
        print("No user name detected.")

def view_users():
    # Use commas to print lists alongside strings
    print("\n--- User Status ---")
    print("Active users:", active_users)
    print("Disabled users:", disabled_users)
    print("-------------------\n")

def move_user():
    """Wrapper function to handle the submenu logic for moving users"""
    print("\n1. Disable a User")
    print("2. Enable a User")
    choice = input("Select movement option: ")
    
    if choice == "1":
        disable_user()
    elif choice == "2":
        enable_user()
    else:
        print("Invalid movement selection.")

def disable_user():
    if not active_users:
        print("\nNo active users to disable.")
        return

    print("\nDisable a User")
    for i, name in enumerate(active_users):
        print(f"{i}: {name}")

    try:
        index = int(input("Enter index to disable: "))
        removed_user = active_users.pop(index)
        disabled_users.append(removed_user)
        print(f"Successfully disabled {removed_user}.")
    except (ValueError, IndexError):
        print("Invalid selection.")

def enable_user():
    if not disabled_users:
        print("\nNo disabled users to enable.")
        return

    print("\nRe-Enable a User")
    for i, name in enumerate(disabled_users):
        print(f"{i}: {name}")

    try:
        index = int(input("Enter index to enable: "))
        restored_user = disabled_users.pop(index)
        active_users.append(restored_user)
        print(f"Successfully reactivated {restored_user}.")
    except (ValueError, IndexError):
        print("Invalid selection.")

def main_menu():
    print("\n--- MAIN MENU ---")
    print("1: Add User")
    print("2: View Users")
    print("3: Enable/Disable Users")
    print("0: Exit")

def main():
    while True:
        main_menu()
        choice = input("Select main option: ")
 
        if choice == "0":
            print("Goodbye.")
            break
        elif choice == "1":
            add_user()
        elif choice == "2":
            view_users()
        elif choice == "3":
            move_user()
        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main()