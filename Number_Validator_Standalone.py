# number_validity_and_exit.py

def number_validity_and_exit():
    '''Asks the user to enter a number or 'xxx' to quit and checks if it is valid (between 1 and 200)'''
    user_input = input("\nEnter a number between or equal to 1 and 200 to find its factors or 'xxx' to quit: ").lower()

    if user_input == "xxx":
        return None  # Exit command

    try:
        number = int(user_input)  # Try converting input to an integer
        if 1 <= number <= 200:
            return number  # Return the number if it is valid
        else:
            print("Please enter a number between 1 and 200.")  # Notify user if input is out of range
            return number_validity_and_exit()  # Ask again recursively
    except ValueError:
        print("Invalid input. Please enter an integer. Or type 'xxx' to exit.")
        return number_validity_and_exit()  # Ask again recursively

def main():
    number = number_validity_and_exit()  # Prompt the user for a valid number
    print(f"You entered: {number}" if number else "Exiting the program.")

main()
    