## Loop example

fruits = ["apple", "Peach", "Pear"]
for fruit in fruits:
    print(fruit)


## Challenge

student_scores = [150, 142, 185, 128, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 192]

## sum
sum = 0
for score in student_scores:
    sum += score

print(sum)

##max
max = 0
for score in student_scores:
    if max < score:
        max = score

print(max)

## range

range_sum = 0
for num in range(1, 101):
    range_sum += num

print(range_sum)