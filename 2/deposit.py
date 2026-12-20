

import account


def deposit():

    amount = int(input("Enter deposit amount: "))

    if amount > 0:
        account.balance = account.balance + amount

        print("Deposit successful!")
        print("New balance:", account.balance)

    else:
        print("Invalid amount!")