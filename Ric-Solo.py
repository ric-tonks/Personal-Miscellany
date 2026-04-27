##START APP
##    CREATE ACTIVE USER LIST
##    CREATE DISABLED USER LIST
##

#went straight to empty dictionary, no disadvantage over lists?
active_users = []
disabled_users = []

#main menu function


#1: Add User
##IF MENU ITEM 1
##    # CAPTURE USER INFO
##    INPUT NEW USERNAME
##    ADD TO USER LIST

def add_user(active_users):
    new_user = input("Enter user name: ").strip()
    if new_user:
        if new_user in active_users:
            print(f"'{new_user}' already has an account.")
        else:
            active_users.append(new_user)
            print(f"'{new_user}' account registered.")
    else:
        print("No user name detected.")
 

#2 View lists
##IF MENU ITEM 2
##    LIST ACTIVE USERS
##    LIST DISABLED USERS
def view_users():
    print ("Active users: " [active_users])
    print ("Disabled users: " [disabled_users])


##IF MENU ITEM 3
##
##    DISABLE USER - MOVE TO DISABLED LIST
##    ENABLE USER - MOVE TO ACTIVE LIST
##
#3: Disable/Enable user

#Disable
def disable_user():
    #check for empty list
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
        print(f"\nSuccessfully disabled {removed_user}.")
    except (ValueError, IndexError):
        print("Invalid selection.")
#Enable
def enable_user():
    # Check for empty list
    if not disabled_users:
        print("\nNo disabled users to enable.")
        return

    print("\nRe-Enable a User")
    # Show the disabled list
    for i, name in enumerate(disabled_users):
        print(f"{i}: {name}")

    try:
        index = int(input("Enter index to enable: "))
        
        # Populate from disabled, append to active
        restored_user = disabled_users.pop(index)
        active_users.append(restored_user)
        
        print(f"\nSuccessfully reactivated {restored_user}.")
    except (ValueError, IndexError):
        print("Invalid selection.")







#Submenu 1


#Submenu 2



#Submenu 3



##DISPLAY MENU:
##    MENU ITEM 1 = ADD USER
##    MENU ITEM 2 = VIEW USERS ACTIVE/DISABLED
##    MENU ITEM 3 = ENABLE/DISABLE USERS
##    MENU ITEM 0 = EXIT APP
##


# Main menu loop
def main():

    while True:
        main_menu()
        choice = input("Select main option", {"0", "1", "2", "3"})
##IF MENU ITEM 0
##    EXIT APP
##
        if choice == "0":
            print("Goodbye.")
            break
 
        elif choice == "1":
            add_user()
 
        elif choice == "2":
            view_users({active_users}, {disabled_users})
 
        elif choice == "3":
            move_user()
        
 
if __name__ == "__main__":
    main()




### STRETCH GOAL
##
##INCLUDE PASSWORDS
##    EACH USER SHOULD BE A DICTIONARY WITH NAME AND PASSWORD KEYS
##    USER LIST SHOULD BE A LIST OF DICTIONARIES
##    ADD_USER FUNCTION CAPTURES USERNAME AND PASSWORD
##
##CREATE MENU ITEM 4 = TEST LOGIN
##    IF USERNAME AND PASSWORD INPUT == STORED USERNAME AND PASSWORD
##    PRINT "ACCESS GRANTED"
##
##PERSIST USERS TO CSV
##
### BEST PRACTICE
##
##FUNCTIONS ARE SEPARATED FROM MAIN CODE
##
##PROVIDE EVIDENCE OF PLANNING