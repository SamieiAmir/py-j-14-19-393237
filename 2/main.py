

import menu
import account
import deposit
import withdraw
import transfer
import exit_atm


atm_functions = [
    menu.show_menu,
    account.show_balance,
    deposit.deposit,
    withdraw.withdraw,
    transfer.transfer,
    account.show_destination_balance,
    exit_atm.exit_atm
]


def main():

    while True:

        atm_functions[0]()

        choice = input("\nEnter your choice: ")

        match choice:

            case "1":
                atm_functions[1]()

            case "2":
                atm_functions[2]()

            case "3":
                atm_functions[3]()

            case "4":
                atm_functions[4]()

            case "5":
                atm_functions[5]()

            case "6":
                atm_functions[6]()
                break

            case _:
                print("Invalid choice!")


main()