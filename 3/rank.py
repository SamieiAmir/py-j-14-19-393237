


import score


def show_rank():

    if score.played:

        if score.last_score >= 90:
            print("Your rank: Excellent!")

        elif score.last_score >= 70:
            print("Your rank: Very Good!")

        elif score.last_score >= 50:
            print("Your rank: Good!")

        elif score.last_score >= 30:
            print("Your rank: Average!")

        else:
            print("Your rank: Beginner!")

    else:
        print("You haven't played yet!")
