print("===== PYTHON EXCEPTION HANDLING =====")
while True:
    try:
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))
        operation = input(
            "Choose operation (+, -, *, /): "
        )
        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            result = num1 / num2
        else:
            print("Invalid operation!")
            continue
    except ValueError:
        print("Error: Please enter valid numbers.")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    else:
        print("Result:", result)
    finally:
        print("Calculation attempt completed.")
    again = input("\nCalculate again? (yes/no): ").lower()
    if again != "yes":
        print("Thank you for using the calculator!")
        break
