def calculator():
    """Simple calculator app that takes two numbers and performs operations."""
    
    print("=" * 50)
    print("          SIMPLE CALCULATOR APP")
    print("=" * 50)
    
    try:
        # Get two numbers from the user
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))
        
        # Display available operations
        print("\n" + "=" * 50)
        print("Select an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulus (%)")
        print("6. Exponentiation (**)")
        print("=" * 50)
        
        choice = input("\nEnter your choice (1/2/3/4/5/6): ").strip()
        
        # Perform the calculation based on user choice
        if choice == '1':
            result = num1 + num2
            operation = "Addition"
        elif choice == '2':
            result = num1 - num2
            operation = "Subtraction"
        elif choice == '3':
            result = num1 * num2
            operation = "Multiplication"
        elif choice == '4':
            if num2 == 0:
                print("\nError: Cannot divide by zero!")
                return
            result = num1 / num2
            operation = "Division"
        elif choice == '5':
            if num2 == 0:
                print("\nError: Cannot perform modulus with zero!")
                return
            result = num1 % num2
            operation = "Modulus"
        elif choice == '6':
            result = num1 ** num2
            operation = "Exponentiation"
        else:
            print("\nError: Invalid choice! Please select 1-6.")
            return
        
        # Display the result
        print("\n" + "=" * 50)
        print(f"Operation: {operation}")
        print(f"{num1} and {num2}")
        print(f"Result: {result}")
        print("=" * 50)
        
    except ValueError:
        print("\nError: Please enter valid numbers!")

if __name__ == "__main__":
    calculator()
