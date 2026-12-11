def showOption():
    print("Options: ")
    print("1 - Show count")
    print("2 - Increase count")
    print("3 - Reset count")
    print("0 - Exit")
    return None
def askChoice():
    user_entry = input("Your choice: ")
    if user_entry.isnumeric():
        return user_entry
    else:
        return -1

def main():
    print("Program starting.")
    count = 0

    while True:
        showOption()
        choice = askChoice()

        if choice == "1":
            print(f'Current count: {count}\n')
        elif choice == "2":
            count += 1
            print(f'Count increased!')
        elif choice == "3":
            count = 0
            print("Cleared count!")
        elif choice == "0":
            print("Exiting program.")
            print("\nProgram ending.")
            break
        else:
            print("Unknown option!\n")
main() 
