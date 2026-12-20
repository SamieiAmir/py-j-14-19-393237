import exam_state

def show_result():
    if exam_state.played:
        print("Your Score:", exam_state.last_score)

        if exam_state.last_score > 20:
            print("Result: Accepted")
        elif exam_state.last_score >= 15:
            print("Result: Needs Review")
        else:
            print("Result: Rejected")
    else:
        print("You have not taken the exam yet.")
