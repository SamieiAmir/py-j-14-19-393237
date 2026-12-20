import exam_data
import exam_state

def start_exam():
    exam_state.score = 0
    exam_state.played = True

    for i in range(len(exam_data.employment_questions)):
        print("\nQuestion", i + 1)
        print(exam_data.employment_questions[i])
        answer = input("Answer: ")

        if answer == exam_data.employment_answers[i]:
            print("Correct! +2 points")
            exam_state.score = exam_state.score + 2
        else:
            print("Wrong! -1 point")
            exam_state.score = exam_state.score - 1

    exam_state.last_score = exam_state.score
    print("\nExam finished!")
