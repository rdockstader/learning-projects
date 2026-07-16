from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

LATTE = "latte"
ESPRESSO = "espresso"
CAPPUCCINO = "cappuccino"
REPORT = "report"
EXIT = "exit"



def get_user_selection():
    while True:
        user_selection = input(f"What would you like ({ESPRESSO}/{LATTE}/{CAPPUCCINO})").lower().strip()
        if user_selection not in (ESPRESSO, LATTE, CAPPUCCINO, REPORT, EXIT):
            print(f"{user_selection} is not a valid option.")
        else:
            return user_selection
            

machine_menu = Menu()
coffee_machine = CoffeeMaker()
register = MoneyMachine()



while True:
    user_selection = get_user_selection()

    if user_selection == "report":
        coffee_machine.report()
        register.report()
        continue
    elif user_selection == "exit":
        print("shutting down coffee machine....")
        break

    item = machine_menu.find_drink(user_selection)

    if not coffee_machine.is_resource_sufficient(item):
        continue

    register.make_payment(item.cost)
    coffee_machine.make_coffee(item)

print("machine shut down. Good night.")