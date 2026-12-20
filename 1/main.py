



import menu
import products
import shopping
import cart
import wallet
import exit_shop


def main():

    while True:

        menu.show_menu()

        choice = input("\nEnter your choice: ")

        match choice:

            case "1":
                products.show_products()

            case "2":
                shopping.buy_product()

            case "3":
                cart.show_cart()

            case "4":
                wallet.show_wallet()

            case "5":
                exit_shop.exit_shop()
                break

            case _:
                print("Invalid choice!")


main()
