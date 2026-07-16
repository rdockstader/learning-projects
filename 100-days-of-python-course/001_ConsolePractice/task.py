# basic console output
print("Hello, World!")
print("Hello" + " " + "Ryan!")

# input passed directly to print
print("Hello" + " " + input("What is your name? ") + "!")

# input stored in a variable, and then used in the print function
name : str = input("What is your name? ")
name_length = len(name)
print("Hello, " + name + "!, you have " + str(name_length) + " characters in your name.")