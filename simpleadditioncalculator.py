print("=== SIMPLE ADDITION CALCULATOR ===")

try:
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    result = a + b
    print(f"{a} + {b} = {result}")
except ValueError:
    print("Invalid input! Please enter numbers only.")