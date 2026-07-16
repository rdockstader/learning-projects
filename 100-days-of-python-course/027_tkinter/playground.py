
def add(*args):
    result = 0
    for n in args:
        result += n

    return result

# * is a spread operator in python. 
print(add(*range(0, 10)))