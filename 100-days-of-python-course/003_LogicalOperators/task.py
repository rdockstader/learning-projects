#####################################
# Lesson 22 - control flow - if / else
#####################################

# basic if statement
if True == True:
    print("This is true")
else:
    print("This is false")  


# theme park problem
print("Wecome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the roller coaster!")
else:
    print("Sorry, you have to grow taller before you can ride...")


#####################################
# Lesson 23 - Modulo operator
#####################################

number = int(input("Please enter a number (10, 11, 12, 30, 42302, etc. ): "))
if number % 2 == 0:
    print("Your number is even!")
else:
    print("Your number is odd!")

#####################################
# Lesson 24 - nested ifs
#####################################

print("Welcome to the roller coaster!")
height = int(input("What is your height in CM? "))
if height >= 120:
    print("You can ride the roller coaster!")
    age = int(input("What is your age? "))
    if age > 18:
        print("Your ticket cost will be $12")
    elif age <= 18 & age > 12:
        print("Your ticket will be $7")
    else:
        print("Your ticket will be $5")

#####################################
# Coding Excercise 5: BMI w/ interpretations
#####################################

weight = 85
height = 1.85

bmi = weight / (height ** 2)

# 🚨 Do not modify the values above
# Write your code below 👇
if bmi < 18.5:
    print("underweight")
elif (bmi >= 18.5) & (bmi < 25):
    print("normal weight")
else:
    print("overweight")

#####################################
# Lesson 25 - multiple ifs
#####################################

print("Welcome to the roller coaster!")

height = int(input("What is your height in CM? "))
if height >= 120:
    total_bill = 0
    print("You can ride the roller coaster!")
    age = int(input("What is your age? "))
    if age > 18:
        total_bill += 12
    elif age <= 18 & age > 12:
        total_bill += 7
    else:
        total_bill += 5
    wants_photos = input("do you want a photo?? (Y/N)")
    if (wants_photos == "Y") | (wants_photos == "y"):
        total_bill += 3
    print(f"Your total bill will be ${total_bill}")
else:
    print("sorry, you can't ride the roller coaster")
