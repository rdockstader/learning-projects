print("Wecome to the tip Calculator!")
total_bill = float(input("What was the bill total? "))
tip_percent = int(input("How much tip would you like to give? 10, 12, 15, etc. "))
num_people = int(input("How many people to split the bill? "))

tip_with_bill = total_bill + (total_bill * (tip_percent / 100))

split_tip_with_bill = tip_with_bill / num_people

amount_rounded = round(split_tip_with_bill, 2)

print(f"Each person should pay: ${amount_rounded}")