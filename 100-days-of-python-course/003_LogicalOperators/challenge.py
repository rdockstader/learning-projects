print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M, or L? ")
pepporoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

total_bill = 0
# todo: work out how much they need to pay based on their size choice
if size == "L":
    total_bill = 25
elif size == "M":
    total_bill = 20
else:
    total_bill = 15


# todo: work out how much to add to their bill based on their pepperoni choice
if pepporoni == "Y":
    if size == "S":
        total_bill += 2
    else:
        total_bill += 3

# todo: work out their final amount based on whether if they want extra cheese
if extra_cheese == "Y":
    total_bill += 1

print(f"Your total bill will be ${total_bill}")