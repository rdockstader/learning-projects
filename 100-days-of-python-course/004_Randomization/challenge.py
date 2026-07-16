
import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

friend_index = random.randint(0, len(friends))
friend_to_pay = random.choice(friends)

print(f"{friends[friend_index]} must pay the bill!!")
print(f"{friend_to_pay} must pay the bill!!")