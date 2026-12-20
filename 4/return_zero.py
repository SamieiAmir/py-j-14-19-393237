import elevator


def return_zero():
    if elevator.current_floor > 0:
        for floor in range(elevator.current_floor - 1, -1, -1):
            print("Moving down to floor:", floor)
            elevator.total_moves = elevator.total_moves + 1

        elevator.current_floor = 0
        print("Elevator returned to floor zero.")

    else:
        print("Elevator is already on floor zero.")
