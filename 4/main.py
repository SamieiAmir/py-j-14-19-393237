import menu
import elevator
import floor
import return_zero
import exit_elevator


elevator_functions = [
    menu.show_menu,
    floor.select_floor,
    elevator.show_current_floor,
    return_zero.return_zero,
    exit_elevator.exit_elevator
]


def main():
    while True:
        elevator_functions[0]()

        choice = input("\nChoose an option: ")

        match choice:
            case "1":
                elevator_functions[1]()
            case "2":
                elevator_functions[2]()
            case "3":
                elevator_functions[3]()
            case "4":
                elevator_functions[4]()
                break
            case _:
                print("Invalid option!")


if __name__ == "__main__":
    main()
