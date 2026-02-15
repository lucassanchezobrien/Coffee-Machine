MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

while True:
    enough = True
    choice = input("MENU\n1. Espresso (1.5$)\n2. Latte (2.5$)\n3. Cappuccino (3$)\nWhat do you want to order: ").lower()

    if choice[0] == "1" or choice[0] == "e":

        for ingredient in MENU["espresso"]["ingredients"]:
            if resources[ingredient] < MENU["espresso"]["ingredients"][ingredient]:
                print(f"There isn't enough {ingredient}.")
                enough = False
        if not enough:
            continue

        for ingredient in MENU["espresso"]["ingredients"]:
            resources[ingredient] -= MENU["espresso"]["ingredients"][ingredient]

        try:
            quarters = (int(input("How many quarters? (0.25$): ")) * 0.25)
            dimes = (int(input("How many dimes? (0.10$): ")) * 0.10)
            nickles = (int(input("How many nickles? (0.05$): ")) * 0.05)
            pennies = (int(input("How many pennies? (0.01$): ")) * 0.01)
            money_entered = (quarters + dimes + nickles + pennies)

            if money_entered > MENU["espresso"]["cost"]:
                print(f"Your change is {round(money_entered - MENU['espresso']['cost'], 2)}$")
                print("Here is your espresso ☕️. Enjoy!")
            elif money_entered == MENU["espresso"]["cost"]:
                print("Here is your espresso ☕️. Enjoy!")
                continue
            else:
                print("You didn't enter enough money.")
                continue

        except ValueError:
            print("Please enter a correct number.")
            continue

    elif choice[0] == "2" or choice[0] == "l":

        for ingredient in MENU["latte"]["ingredients"]:
            if resources[ingredient] < MENU["latte"]["ingredients"][ingredient]:
                print(f"There isn't enough {ingredient}.")
                enough = False
        if not enough:
            continue

        for i in MENU["latte"]["ingredients"]:
            resources[i] -= MENU["latte"]["ingredients"][i]

        try:
            quarters = (int(input("How many quarters? (0.25$): ")) * 0.25)
            dimes = (int(input("How many dimes? (0.10$): ")) * 0.10)
            nickles = (int(input("How many nickles? (0.05$): ")) * 0.05)
            pennies = (int(input("How many pennies? (0.01$): ")) * 0.01)
            money_entered = (quarters + dimes + nickles + pennies)

            if money_entered > MENU["latte"]["cost"]:
                print(f"Your change is {round(money_entered - MENU['latte']['cost'], 2)}$")
                print("Here is your latte ☕️. Enjoy!")
            elif money_entered == MENU["latte"]["cost"]:
                print("Here is your latte ☕️. Enjoy!")
                continue
            else:
                print("You didn't enter enough money.")
                continue

        except ValueError:
            print("Please enter a correct number.")
            continue

    elif choice[0] == "3" or choice[0] == "c":

        for ingredient in MENU["cappuccino"]["ingredients"]:
            if resources[ingredient] < MENU["cappuccino"]["ingredients"][ingredient]:
                print(f"There isn't enough {ingredient}.")
                enough = False
        if not enough:
            continue

        for ingredient in MENU["cappuccino"]["ingredients"]:
            resources[ingredient] -= MENU["cappuccino"]["ingredients"][ingredient]

        try:
            quarters = (int(input("How many quarters? (0.25$): ")) * 0.25)
            dimes = (int(input("How many dimes? (0.10$): ")) * 0.10)
            nickles = (int(input("How many nickles? (0.05$): ")) * 0.05)
            pennies = (int(input("How many pennies? (0.01$): ")) * 0.01)
            money_entered = (quarters + dimes + nickles + pennies)

            if money_entered > MENU["cappuccino"]["cost"]:
                print(f"Your change is {round(money_entered - MENU['cappuccino']['cost'], 2)}$")
                print("Here is your cappuccino ☕️. Enjoy!")
            elif money_entered == MENU["cappuccino"]["cost"]:
                print("Here is your cappuccino ☕️. Enjoy!")
                continue
            else:
                print("You didn't enter enough money.")
                continue

        except ValueError:
            print("Please enter a correct number.")
            continue
    elif choice[0] == "r":
        print(resources)
