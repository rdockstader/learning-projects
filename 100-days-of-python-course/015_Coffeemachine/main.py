LATTE = "latte"
ESPRESSO = "espresso"
CAPPUCCINO = "cappuccino"
REPORT = "report"
EXIT = "exit"

WATER = "water"
COFFEE = "coffee"
MILK = "milk"

COST = "cost"
MONEY = "money"

INGREDIENTS = "ingredients"

MENU = {
    ESPRESSO: {
        INGREDIENTS: {
            WATER: 50,
            COFFEE: 18,
        },
        COST: 1.5,
    },
    LATTE: {
        INGREDIENTS: {
            WATER: 200,
            MILK: 150,
            COFFEE: 24,
        },
        COST: 2.5,
    },
    CAPPUCCINO: {
        INGREDIENTS: {
            WATER: 250,
            MILK: 100,
            COFFEE: 24,
        },
        COST: 3.0,
    }
}

current_resources = {
    WATER: 300,
    MILK: 200,
    COFFEE: 100,
    MONEY: 0.0
}

def get_user_selection():
    while True:
        user_selection = input(f"What would you like ({ESPRESSO}/{LATTE}/{CAPPUCCINO})").lower().strip()
        if user_selection not in (ESPRESSO, LATTE, CAPPUCCINO, REPORT, EXIT):
            print(f"{user_selection} is not a valid option.")
        else:
            return user_selection
        
def get_coin_amount(phrase):
    while True:
        raw = input(phrase).strip()
        try:
            return float(raw)
        except ValueError:
            print(f"'{raw}' is not a valid input. Please enter a number.")

def get_total_coin_amount(quarters, dimes, nickels, pennies):
    total_amount = 0.0
    total_amount += (quarters * .25)
    total_amount += (dimes * .1)
    total_amount += (nickels * .05)
    total_amount += (pennies * .01)

    return total_amount

def has_resources(order_type):
    order_ingredients = MENU[order_type][INGREDIENTS]
    for ingredient, amount in order_ingredients.items():
        if current_resources[ingredient] < amount:
            print(f"Sorry, there is not enough {ingredient}.")
            return False
    return True

def use_resources(item_name):
    for ingredient, amount in MENU[item_name][INGREDIENTS].items():
        current_resources[ingredient] -= amount
    current_resources[MONEY] += MENU[item_name][COST]

def report():
    print(f"Water: {current_resources[WATER]}ml")
    print(f"Milk: {current_resources[MILK]}ml")
    print(f"Coffee: {current_resources[COFFEE]}g")
    print(f"Money ${current_resources[MONEY]}")

def take_payment():
    print("Please insert coins.")
    quarters = get_coin_amount("How Many quarters?: ")
    dimes = get_coin_amount("How Many dimes?: ")
    nickels = get_coin_amount("How Many nickels?: ")
    pennies = get_coin_amount("How Many pennies?: ")
    total = get_total_coin_amount(quarters, dimes, nickels, pennies)

    return total

def get_change(cost, payment):
    change = payment - cost
    print(f"Here is your ${change:.2f} in change.")
    return change

def pour_order(order):
    use_resources(order)
    print(f"Here is your {order}. Enjoy!")

while True:
    user_selection = get_user_selection()

    if user_selection == "report":
        report()
        continue
    elif user_selection == "exit":
        print("shutting down coffee machine....")
        break

    if not has_resources(user_selection):
        continue

    payment = take_payment()
    item = MENU[user_selection]
    cost = item[COST]
    if payment < cost:
        print("sorry that's not enough money. Money refunded.")
        continue

    get_change(cost, payment)
    pour_order(user_selection)

print("machine shut down. Good night.")