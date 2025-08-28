def statement_generator(statement, decoration):
    """Decorates statements for making headings"""
    print(f"\n{decoration * 5} {statement} {decoration * 5}")
#The statement generator function above creates a pattern-type heading by taking an input for the statement and another for decoration


def instructions():
    statement_generator("Instructions", "-")
    print('''
  Instructions:
- You will be asked to enter a number between or equal to 1 and 200
- If a valid input is taken, then the program will show you the factors of that number
- To exit the program, type 'xxx' when it asks for the input.

It is so simple it may as well be magic, Anyways, hope you find it useful :)
    ''')
#Instructions function is self-explanatory, it prints out the instructions for the program when prompted and uses the statement generator function to decorate itself.


def number_validity_and_exit():
    user_input = input(f"\nEnter a number between or equal to 1 and 200 to find its factors or 'xxx' to quit: ").lower()

    if user_input == "xxx":
        return None #If user wishes to exit, it returns a "None" instead of a number.

    try:
        number = int(user_input) #Uses the same variable "User-input" but accepts integers only. but if the user types xxx, then it will exit for them, as it is the same variable. if it isn't
                                 # xxx, then it prompts the ValueError
                                 #This is done so we do not have to use seperate lines and multiple inputs to check for an exit.
        if 1 <= number <= 200:
            return number
        # checks if input is within range and returns the number if valid.
        else:
            print(f"Please enter a number between 1 and 200.")
            return number_validity_and_exit()
        # makes the user enter a valid number if the number entered is not within range.
    except ValueError:
        print("Invalid input. Please enter an integer. Or type xxx to exit.")
        return number_validity_and_exit()
    # This exemption is used if user tries to type a string when it's asking for numbers and returns the user to the beginning of the function if the input consists of letters/



#This function, as the name suggests, verifies the input to ensure expected values are recieved.
#It also helps the user exit when they want by breaking the infinite loop, provided that the user types "xxx"



def factor_and_sqrt_finder(numbertofactor):
    factors = []  #creates a list
    for factor in range(1, numbertofactor + 1): #In range of 1 to the number entered
        if numbertofactor % factor == 0: #Divide it with the range of numbers, and if a number causes the remainder to be zero
            factors.append(factor) #add it to the list of factors

    print(f"All factors of {numbertofactor}: {factors}") #print them out

    if len(factors) == 1:
        print("Fun Fact! The number 1 is Unity, because it can only be divided by itself.")
    elif len(factors) == 2:
        print("This is a prime number!")
    else:
        print("This is a composite number")

    if len(factors)%2 == 1:
        print("It is a perfect square!")
    if len(factors)%2 == 0:
        print("It is not a perfect square :(")

# Main program routine

print("Welcome to the factor calculator!")

want_instructions = input("Press <enter> to read the instructions or any key, then enter to continue: ")
if want_instructions == "":
    instructions()
    statement_generator("*-*-*-*-*-*-","-")

while True:

    number = number_validity_and_exit()
    if number is None:
        statement_generator("Thanks for using our program. Goodbye!" ,"<>")
        break
    else:
        factor_and_sqrt_finder(number)

        statement_generator("Welcome! (Again)","=" )





