import exam_state

def restart_exam():
    exam_state.score = 0
    exam_state.last_score = 0
    exam_state.played = False
    print("Exam restarted successfully!")
