

import menu
import quiz
import score
import rank
import exit_game


quiz_functions = [
    menu.show_menu,
    quiz.start_quiz,
    score.show_score,
    rank.show_rank,
    exit_game.exit_game
]


def main():

    while True:

        quiz_functions[0]()

        choice = input("\nEnter your choice: ")

        match choice:

            case "1":
                quiz_functions[1]()

            case "2":
                quiz_functions[2]()

            case "3":
                quiz_functions[3]()

            case "4":
                quiz_functions[4]()
                break

            case _:
                print("Invalid choice!")


main()
