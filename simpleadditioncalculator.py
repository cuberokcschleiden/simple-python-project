# Display the title of the program
print("=== SIMPLE ADDITION CALCULATOR ===")

# Use try-except to handle invalid (non-numeric) input
try:
    # Ask the user to enter the first number and convert it to float
    a = float(input("Enter the first number: "))
    
    # Ask the user to enter the second number and convert it to float
    b = float(input("Enter the second number: "))
    
    # Add the two numbers
    result = a + b
    
    # Display the result of the addition
    print(f"{a} + {b} = {result}")

# This runs if the user enters something that is not a number
except ValueError:
    print("Invalid input! Please enter numbers only.")
