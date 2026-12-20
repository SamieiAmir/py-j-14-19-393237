import menu
import cinema
import normal_ticket
import vip_ticket
import discount
import invoice
import exit_cinema

cinema_functions = [
    menu.show_menu,
    normal_ticket.buy_normal_ticket,
    vip_ticket.buy_vip_ticket,
    discount.calculate_discount,
    invoice.show_invoice,
    exit_cinema.exit_cinema
]

def main():
    while True:
        choice = input("\nEnter your choice: ")

        if choice == "1":
            cinema_functions[1]()
        elif choice == "2":
            cinema_functions[2]()
        elif choice == "3":
            cinema_functions[3]()
        elif choice == "4":
            cinema_functions[4]()
        elif choice == "5":
            cinema_functions[5]()
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    cinema_functions[0]()
    main()
