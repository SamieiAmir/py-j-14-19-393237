

import account


def transfer():

    account_number = input("Enter destination account: ")
    amount = int(input("Enter transfer amount: "))

    if amount <= 0:
        print("Invalid amount!")

    elif amount > account.balance:
        print("Not enough money!")

    else:
        account.balance = account.balance - amount
        account.other_balance = account.other_balance + amount

        print("Transfer successful!")
        print("Destination account:", account_number)
        print("Transfer amount:", amount)
        print("New balance:", account.balance)