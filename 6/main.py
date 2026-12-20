import menu
import start_exam
import show_result
import restart
import exit_exam

exam_functions = [
    menu.show_menu,
    start_exam.start_exam,
    show_result.show_result,
    restart.restart_exam,
    exit_exam.exit_exam
]

def main():
    while True:
        choice = input("\nChoose an option: ")

        if choice == "1":
            exam_functions[1]()
        elif choice == "2":
            exam_functions[2]()
        elif choice == "3":
            exam_functions[3]()
        elif choice == "4":
            exam_functions[4]()
            break
        else:
            print("Invalid option!")

if __name__ == "__main__":
    exam_functions[0]()
    main()
