def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    if n2 == 0:
        raise ValueError("Cannot divide by 0")
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}


should_set_n1 = True

while True:
    if should_set_n1:
        while True:
            try:
                n1 = float(input("What's the first Number?: ").strip())
                break
            except ValueError:
                print("Please enter a valid number.")
    else:
        n1 = result
    
    print(" ".join(operations))

    while True:
        op = input("Pick an Operation: ").strip()
        if op in operations:
            break
        else:
            print(f"{op} is invalid please type + - * or /")

    while True:
        try:
            n2 = float(input("What's the next Number?: ").strip())
            break
        except ValueError:
            print("Please enter a valid number.")

    result = operations[op](n1, n2)
    print(f"{n1} {op} {n2} = {result}")


    keep_num = input(f"Type 'y' to continue calculating with {result}," + 
                     " or type 'n' to start a new calculation " + 
                     "or type anything else to exit: ").lower()
    
    if keep_num == "y":
        should_set_n1 = False
    elif keep_num == "n":
        should_set_n1 = True
    else:
        break


print("thanks for using the calculator!")
    