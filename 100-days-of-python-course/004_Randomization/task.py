import random
import my_module

## modules

print(my_module.my_favorite_number)

## random integter

random_integer = random.randint(1, 10)
print(random_integer)


## random.random

random_number_0_to_1 = random.random()
print(random_number_0_to_1)

## random float

random_float = random.uniform(0, 1)
print(random_float)


## heads or tails "game"

is_heads = random.random() > .5

if is_heads:
    print("heads!")
else:
    print("tails!")