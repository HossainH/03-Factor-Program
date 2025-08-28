# factor_and_analyze.py

def factor_and_sqrt_finder(number_to_factor):
    """Finds factors of 'number_to_factor'"""
    stop = int(number_to_factor ** 0.5) #find the square root and turn it to integer (rounds up/down)
    factors = []

    for item in range(1, stop + 1): # use values from 1 to the square root found:
        if number_to_factor % item == 0:  # If the number divides evenly
            factors.append(item) #add it to the list

            paired_factor = number_to_factor // item  # Calculate the paired factor
            if paired_factor != item:  # Avoid duplicates for perfect squares
                factors.append(paired_factor)

    return sorted(factors)  # Return the sorted list of factors


def analyze_factors(factors):
    '''Analyze the list of factors to determine number type and if it is a perfect square'''
    if len(factors) == 1:
        number_type = "Unity (only divisible by itself)" #1 is the only factor, so theres 1 factor in the list
    elif len(factors) == 2:
        number_type = "Prime number" # 1 and the number input are the only two factors, so it is prime
    else:
        number_type = "Composite number" #more than 2 factors

    # A perfect square has an odd number of factors
    perfect_square = (len(factors) % 2 == 1) #if argument in brackets is true, then the boolean returns a "1" if not, then None or "0"

    return number_type, perfect_square #returns value for later use


def main():
    # Step 1: Get user input and store it in a variable
    number = int(input("Enter a number to find its factors and analyze it: "))

    # Step 2: Pass the user input to the functions
    factors = factor_and_sqrt_finder(number)  # Passing the user input here
    print(f"Factors of {number}: {factors}")

    # Step 3: Pass the list of factors to analyze
    number_type, perfect_square = analyze_factors(factors)  # Passing the list of factors here
    print(f"Number type: {number_type}")
    print(f"Perfect square: {'Yes' if perfect_square else 'No'}")


main()
