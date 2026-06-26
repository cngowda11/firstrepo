import math

def scientific_calculator():
    print("Simple Scientific Calculator")
    print("Available operations: add, subtract, multiply, divide, sqrt, power, sin, cos, tan")
    
    while True:
        operation = input("\nEnter operation (or 'exit' to quit): ").lower()
        
        if operation == "exit":
            print("Exiting calculator. Goodbye!")
            break
        
        if operation in ["add", "subtract", "multiply", "divide", "power"]:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            
            if operation == "add":
                print("Result:", x + y)
            elif operation == "subtract":
                print("Result:", x - y)
            elif operation == "multiply":
                print("Result:", x * y)
            elif operation == "divide":
                if y != 0:
                    print("Result:", x / y)
                else:
                    print("Error: Division by zero!")
            elif operation == "power":
                print("Result:", math.pow(x, y))
        
        elif operation in ["sqrt", "sin", "cos", "tan"]:
            x = float(input("Enter number: "))
            
            if operation == "sqrt":
                print("Result:", math.sqrt(x))
            elif operation == "sin":
                print("Result:", math.sin(math.radians(x)))
            elif operation == "cos":
                print("Result:", math.cos(math.radians(x)))
            elif operation == "tan":
                print("Result:", math.tan(math.radians(x)))
        
        else:
            print("Invalid operation. Try again.")

# Run the calculator
scientific_calculator()
