import random

# letters
letters = [
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z',
    'A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
]

# digits
numbers = [
    '0','1','2','3','4','5','6','7','8','9'
]

# common password symbols (safe cross-platform set)
symbols = [
    '!','@','#','$','%','^','&','*',
    '(',')','-','_','=','+',
    '[',']','{','}',
    ';',':',"'",'"',
    ',', '.', '<','>',
    '/', '?','\\','|','`','~'
]

class options():
    LETTER = 0
    NUMBER = 1
    SYMBOL = 2


print("Welcome to the password Generator!")

num_letters = input("How many letters would you like in your password?  ")
num_letters = int(num_letters)

num_symbols = input("How many symbols would you like in your password? ")
num_symbols = int(num_symbols)

num_numbers = input("How many numbers would you like in your password? ")
num_numbers = int(num_numbers)

total_nums =  num_letters + num_symbols + num_numbers




# other option


password_list = []
for char in range(0, num_letters):
    password_list.append(random.choice(letters))
for char in range(0, num_numbers):
    password_list.append(random.choice(numbers))
for char in range(0, num_symbols):
    password_list.append(random.choice(symbols))

random.shuffle(password_list)

new_pass = ""
for char in password_list:
    new_pass += char

print(new_pass)


# what I did
password = ""
for num in range(0, total_nums):

    opts = []
    if num_letters > 0:
        opts.append(options.LETTER)
    if num_numbers > 0:
        opts.append(options.NUMBER)
    if num_symbols > 0:
        opts.append(options.SYMBOL)

    this_opt = random.choice(opts)

    if this_opt == options.LETTER:
        password += random.choice(letters)
        num_letters -= 1
    elif this_opt == options.NUMBER:
        password += random.choice(numbers)
        num_numbers -= 1
    elif this_opt == options.SYMBOL:
        password += random.choice(symbols)
        num_symbols -= 1


print(password)