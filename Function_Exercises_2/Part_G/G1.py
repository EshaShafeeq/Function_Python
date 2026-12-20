

def calculator(a, b, op):
    
    if op == "+":
        return a + b
    
    elif op == "-":
        return a - b
    
    elif op == "*":
        return a * b
    
    elif op == "/":
        if b == 0:
            return "Error: cannot divide by zero"
        else:
            return a / b
    else:
        return f"Error: unknown operator '{op}'"



print(calculator(10, 5, "+"), calculator(10, 5, "/"), calculator(10, 0, "/"), 
calculator(10, 5, "%")) 
