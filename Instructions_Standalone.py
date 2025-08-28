# Change task 1 2 3, with desired instructions

def instructions():
    '''Displays instructions to the user about how the program works'''
    print('''  
  Instructions:
- task1
- task2
- task3
  (Add a witty comment here, or delete this line)
    ''')

def main():
    view_instructions = input("Would you like to view the instructions? (y/n): ")
    if view_instructions.lower() == 'y':
        instructions()

main()
