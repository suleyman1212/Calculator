operations = {}

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
        return None

operations["+"] = add
operations["-"] = subtract
operations["*"] = multiply
operations["/"] = divide

def get_int_input(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter an integer.")

def process():
    work = True
    a = get_int_input("Hello, we would like you to input the first number: ")
    
    while work == True:
        o = input("Now, we would like you to input a mathematical operator (+, -, *, /): ")
        
        if o not in operations:
            print("Invalid operator! Please enter one of +, -, *, or /.")
            continue
        
        b = get_int_input("Last but not least, we would like you to input the second number: ")
        res = operations[o](a, b)
        
        if res is not None:
            print("Result:", res)
            d = input("Do you want to keep working with the previous result? Type 'y' or 'n': ")
            
            if d.lower() == "y":
                a = res
            else:
                work = False
                process()

process()