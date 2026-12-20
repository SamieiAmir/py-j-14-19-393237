


last_score = 0
played = False


def show_score():

    if played:
        print("Your score:", last_score, "/ 100")

    else:
        print("You haven't played yet!")
