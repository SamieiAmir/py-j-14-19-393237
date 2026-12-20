

import account


def withdraw():

    amount = int(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid amount!")

    elif amount > account.balance:
        print("Not enough money!")

    else:
        account.balance = account.balance - amount

        print("Withdrawal successful!")
        print("New balance:", account.balance)