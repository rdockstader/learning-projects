def is_prime(num):
    for i in range(2, num):
        if num % i == 0:
            return False
        
    return True


print(is_prime(3))
print(is_prime(1))
print(is_prime(8))
print(is_prime(7))
print(is_prime(90))
        

# global scope
my_variable = "word"        

def my_function():
    global my_variable
    my_variable = "good"
    print("hello from the function")

my_function()
print(my_variable)


#constants - you can tell a contant when it's all uppercased, you can use these anywheres
GOOGLE_URL = "Https://google.com"