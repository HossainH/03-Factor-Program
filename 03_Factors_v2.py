def statement_generator(statement, decoration):
    # Prints a decorated heading with the statement in the middle and decorations on both sides
    print(f"\n{decoration * 5} {statement} {decoration * 5}")
# The statement generator function creates a pattern-type heading by taking an input for the statement and another for decoration


def instructions():
    # Displays instructions to the user about how the program works (pretty self explanatory)
    statement_generator("Instructions", "-")  # Prints "Instructions" decorated with "-"
    print('''  
  Instructions:
- You will be asked to enter a number between or equal to 1 and 200
- If a valid input is taken, then the program will show you the factors of that number
- To exit the program, type 'xxx' when it asks for the input.

It is so simple it may as well be magic, Anyways, hope you find it useful :)
    ''')
# It uses the statement generator function to decorate itself


def number_validity_and_exit():
    # This function asks the user to enter a number or 'xxx' to quit, checks if the input is valid (between 1 and 200), and returns the number or None (if xxx is typed)
    user_input = input("\nEnter a number between or equal to 1 and 200 to find its factors or 'xxx' to quit: ").lower()

    if user_input == "xxx":
        return None  # If user wants to exit, return None instead of a number

    try:
        number = int(user_input)  # Try converting input to an integer
        if 1 <= number <= 200:
            return number  # Return the number if it is in the valid range
        else:
            print("Please enter a number between 1 and 200.")  # Tell user input is out of range
            return number_validity_and_exit()  # Send user back to the function until they enter a valid number, or an exit code
    except ValueError: # If input is not integer OR xxx, then it does the following,
        print("Invalid input. Please enter an integer. Or type 'xxx' to exit.")
        return number_validity_and_exit()  # Ask again recursively


def factor_and_sqrt_finder(numbertofactor):
    # Finds all factors of the given number more efficiently by checking up to its square root (updated from before)
    factors = []  # List to store factors
    factor = 1  # Start factor checking from 1 (1 is a factor to everything so it is used as the baseline here)

    while factor * factor <= numbertofactor:  # Loop while factor squared is less than or equal to numbertofactor
        if numbertofactor % factor == 0:  # Check if factor divides numbertofactor exactly (no remainder)
            factors.append(factor)  # Add factor to the list

            paired_factor = numbertofactor // factor  # Calculate the paired factor (number divided by factor, similar to the tree method to find factor pairs in maths)
            if paired_factor != factor:  # if pair factor is different to factor, then: (this is done to avoid perfect squares having a duplicate factor in the list)
                factors.append(paired_factor)  # Add paired factor to the list

        factor += 1  # Move on to next factor to check

    return sorted(factors)  # Return all factors sorted from lowest to highest.


def analyze_factors(factors):
    # Analyze the list of factors to determine number type and if it is a perfect square

    if len(factors) == 1:
        number_type = "Unity (only divisible by itself)"
    elif len(factors) == 2:
        number_type = "Prime number"
    else:
        number_type = "Composite number"

    # A perfect square has an odd number of factors
    perfect_square = (len(factors) % 2 == 1)

    return number_type, perfect_square  # Return the analysis results


# Main program routine starts here

print("Welcome to the factor calculator!")  # Welcome message

want_instructions = input("Press <enter> to read the instructions or any key, then enter to continue: ")
if want_instructions == "":  # If user presses enter without typing anything
    instructions()  # Show instructions
    statement_generator("*-*-*-*-*-*-", "-")  # Print a decorative separator

while True:
    number = number_validity_and_exit()  # Ask user for input and validate

    if number is None:  # User typed 'xxx' to exit
        statement_generator("Thanks for using our program. Goodbye!", "<>")  # Goodbye message
        break  # Exit the program loop

    factors = factor_and_sqrt_finder(number)  # Get factors of the number
    number_type, perfect_square = analyze_factors(factors)  # Analyze the factors

    statement_generator(f"Factors of {number}", "=")  # Heading for factors
    print("Factors:", factors)  # Show factors list
    print()

    statement_generator("Analysis", "-")  # Heading for analysis
    print(f"- Type: {number_type}")  # Show type of number (prime, composite, etc.)
    print(f"- Perfect square: {'Yes' if perfect_square else 'No'}")  # Show if number is perfect square
    print()

    statement_generator("Welcome! (Again)", "=")  # A decorative line after each run