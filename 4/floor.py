import elevator


def select_floor():
    destination = int(input("Enter destination floor (0-10): "))

    if destination < 0 or destination > 10:
        print("Invalid floor!")

    elif destination > elevator.current_floor:
        for floor in range(elevator.current_floor + 1, destination + 1):
            print("Moving up to floor:", floor)
            elevator.total_moves = elevator.total_moves + 1

        elevator.current_floor = destination
        print("You reached floor", elevator.current_floor)

    elif destination < elevator.current_floor:
        for floor in range(elevator.current_floor - 1, destination - 1, -1):
            print("Moving down to floor:", floor)
            elevator.total_moves = elevator.total_moves + 1

        elevator.current_floor = destination
        print("You reached floor", elevator.current_floor)

    else:
        print("You are already on this floor.")
