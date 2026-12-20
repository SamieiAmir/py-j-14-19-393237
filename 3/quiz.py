


import questions
import score


def start_quiz():

    print("\n1. Geography")
    print("2. History")

    category = input("Choose a category: ")

    total_score = 0

    if category == "1":

        print("\n--- Geography Quiz ---")

        for i in range(len(questions.geo_questions)):

            print("\n", i+1, ".", questions.geo_questions[i])
            print(questions.geo_options[i])

            answer = input("Your answer (A/B/C/D): ")

            if answer.upper() == questions.geo_answers[i]:
                print("Correct!")
                total_score = total_score + 10

            else:
                print("Wrong answer!")

    elif category == "2":

        print("\n--- History Quiz ---")

        for i in range(len(questions.history_questions)):

            print("\n", i+1, ".", questions.history_questions[i])
            print(questions.history_options[i])

            answer = input("Your answer (A/B/C/D): ")

            if answer.upper() == questions.history_answers[i]:
                print("Correct!")
                total_score = total_score + 10

            else:
                print("Wrong answer!")

    else:
        print("Invalid category!")
        return

    score.last_score = total_score
    score.played = True

    print("\n========== QUIZ RESULT ==========")
    print("Your final score:", total_score, "/ 100")
