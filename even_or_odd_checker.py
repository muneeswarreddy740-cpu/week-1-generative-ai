# Week 1 - Question 2: Even or Odd Integer Checker
# Author: P. Muneeswar Reddy (24WU0101006)

def check_even_or_odd():
    try:
        # Ask the user for an integer and convert the input string to an int
        number = int(input("Enter an integer: "))

        # Check divisibility by 2 using the modulo (%) operator
        if number % 2 == 0:
            print(f"{number} is an even number.")
        else:
            print(f"{number} is an odd number.")
    except ValueError:
        print("Invalid input. Please enter a valid whole integer.")


if __name__ == "__main__":
    check_even_or_odd()
