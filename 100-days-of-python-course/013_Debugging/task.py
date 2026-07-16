# original function
def my_function():
    for i in range(1, 20):
        if i == 20:
            print("You got it")

def fixed_function():
    for i in range(1, 21):
        if i == 20:
            print("You got it")

# fixed_function()

# lesson 2

#original code

from random import randint, choice
# dice_images = ["1", "2", "3", "4", "5", "6"]
# dice_num = randint(1, 6)
# print(dice_images(dice_num))



#fixed code
dice_images = ["1", "2", "3", "4", "5", "6"]
dice_num = randint(0, 5)
print(dice_images[dice_num])
# or use random.choice
print(choice(dice_images))

# Lesson 3

# original code
year = int(input("What's your year of birth?"))

if year > 1980 and year < 1994:
    print("You are a millennial.")
elif year > 1994:
    print("You are a Gen Z.")

# fixed code
year = int(input("What's your year of birth?"))

if year > 1980 and year <= 1994:
    print("You are a millennial.")
elif year > 1994:
    print("You are a Gen Z.")
else:
    print("You're not a mellenial, or a Gen Z.")

# Lesson 4

# original code
age = int(input("How old are you?"))

if age > 18:
    print("You can drive at age {age}")

# fixed code

while True:
    try:
        age = int(input("How old are you?"))
        break;
    except ValueError:
        print(f"{age} is not a valid input, please enter your numerical age, such as 24")

if age > 18:
    print(f"You can drive at age {age}")