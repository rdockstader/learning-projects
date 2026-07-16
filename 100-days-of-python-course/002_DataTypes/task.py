
#####################################
# Lesson 14 - primatives
#####################################

# using a negative index, it starts at the end of the array
print("Hello"[-2])

# double quotes always mean a string
print("123" + "456")

# this is a now an integer
print(123 + 456)

# large integer, you can use underscoues to replace commas if you want to manually type a large integer
print (123_456_789)

# floating point number == decimal
print(3.14159)

# booleans = true, false
print(True)
print(False)

#####################################
# Lesson 15 - type error, checking and conversion
#####################################


# type checking
# int
print(type(1234))
# str
print(type("12345"))
# bool
print(type(True))
# float
print(type(3.14159))

# type conversion
print(int("123") + int("456"))

name_of_the_user = input("Please enter your name: ")
length_of_user_name = len(name_of_the_user)

print("Number of letters in your name" + str(length_of_user_name))

#####################################
# Lesson 16 - maths
#####################################

print("My Age " + str(12))
print(123 + 456)
print(7 - 3)
print(3 * 2)
print( 5 / 3)
# divide without implicit conversion
print (5 // 3)
# raised to the power of. I.E 2^3
print (2 ** 3)

# follows PEMDAS () -> ** -> * OR / -> + or -
print(3 * 3 + 3 / 3 - 3) # answer is 7
print(3 * (3 + 3) / 3 - 3) # answer is 3

#####################################
# Coding Exercise 4
#####################################

height = 1.65 
weight = 84

# Write your code here.
# Calculate the bmi using weight and height.
bmi = weight / height ** 2

print(bmi)

#####################################
# Lesson 17 - number manipulation
#####################################

#int conversion just does floor
print(int(bmi))

#round will round according to the regular rules
print(round(bmi, 2))

# assignment operator
score = 0

score += 1

score -= 1

# f-strings
print(f"score {score}")