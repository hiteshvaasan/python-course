import math

#Input - From User
print("=== Calculator v1 ===")
first_num = input("First number: ")
op = input("Operator (+ plus - minus * x  / // % ** sqrt percent): ").strip()

a = float(first_num)
b = None

#Process - Calculation Part
if op != "sqrt":
    second_num = input("Second number: ")
    b = float(second_num)

result = None

if op == "+" or op == "plus":
    result = a + b
elif op == "-" or op == "minus":
    result = a - b
elif op == "*" or op == "x":
    result = a * b
elif op == "**":
    result = a ** b

elif op == "sqrt":
    if a >= 0:
        result = math.sqrt(a)
    else:
        print("Square root of a negative number is not supported.")

elif op == "percent":
    result = (a / 100) * b
    
elif op in ("/", "//", "%"):
    if b == 0:
        print("You can't divide by zero.")
    elif op == "/":
        result = a / b
    elif op == "//":
        result = a // b
    else:
        result = a % b
else:
    print(f"Unknown operator: {op}")


#Output 
if result is not None:
    if result == int(result):
        result = int(result)      # show 7 instead of 7.0
    if op == "sqrt":
        print(f"sqrt({first_num}) = {result}")
    else:
        print(f"{first_num} {op} {second_num} = {result}")