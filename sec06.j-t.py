



wallet = 500000
total_buy = 0

cart_p1 = ""
cart_c1 = 0
cart_p2 = ""
cart_c2 = 0
cart_p3 = ""
cart_c3 = 0

product_names = ["phone", "mouse", "keyboard", "headphone", "flash"]
product_prices = [150000, 50000, 80000, 100000, 40000]

menu = [
    "1. Show Products",
    "2. Buy Product",
    "3. Show Cart",
    "4. Show Wallet",
    "5. Exit"
]

print("\n========== SHOP ==========")
for item in menu:
    print(item)

while True:
    choice = input("\nEnter your choice: ")

    match choice:
        case "1":
            print("\n--- Products ---")
            for i in range(len(product_names)):
                print(product_names[i], "-", product_prices[i])

        case "2":
            product = input("Enter product name: ")
            count = int(input("Enter quantity: "))

            if count <= 0:
                print("Invalid quantity!")
                continue

            price = 0
            found = False
            for i in range(len(product_names)):
                if product == product_names[i]:
                    price = product_prices[i] * count
                    found = True
                    break

            if found == False:
                print("Product not found!")
                continue

            if wallet >= price:
                wallet = wallet - price
                total_buy = total_buy + price
                print("Purchase successful!")

                if cart_p1 == "" or cart_p1 == product:
                    cart_p1 = product
                    cart_c1 = cart_c1 + count
                elif cart_p2 == "" or cart_p2 == product:
                    cart_p2 = product
                    cart_c2 = cart_c2 + count
                elif cart_p3 == "" or cart_p3 == product:
                    cart_p3 = product
                    cart_c3 = cart_c3 + count
                else:
                    print("Cart is full!")
            else:
                print("Not enough money!")

        case "3":
            print("\n--- Shopping Cart ---")
            empty = True
            if cart_p1 != "":
                print(cart_p1, ":", cart_c1)
                empty = False
            if cart_p2 != "":
                print(cart_p2, ":", cart_c2)
                empty = False
            if cart_p3 != "":
                print(cart_p3, ":", cart_c3)
                empty = False
            if empty:
                print("Cart is empty!")

        case "4":
            print("Your wallet:", wallet)

        case "5":
            print("Total purchases:", total_buy)
            print("Goodbye!")
            break

        case _:
            print("Invalid choice!")


balance = 5000000
other_balance = 0

menu = [
    "1. Show Balance",
    "2. Deposit",
    "3. Withdraw",
    "4. Transfer Money",
    "5. Show Destination Balance",
    "6. Exit"
]

print("\n========== ATM ==========")
for item in menu:
    print(item)

while True:
    choice = input("\nEnter your choice: ")

    match choice:
        case "1":
            print("Your balance:", balance, "Toman")

        case "2":
            amount = int(input("Enter deposit amount: "))
            if amount > 0:
                balance = balance + amount
                print("Deposit successful!")
                print("New balance:", balance)
            else:
                print("Invalid amount!")

        case "3":
            amount = int(input("Enter withdrawal amount: "))
            if amount <= 0:
                print("Invalid amount!")
            elif amount > balance:
                print("Not enough money!")
            else:
                balance = balance - amount
                print("Withdrawal successful!")
                print("New balance:", balance)

        case "4":
            account = input("Enter destination account: ")
            amount = int(input("Enter transfer amount: "))
            if amount <= 0:
                print("Invalid amount!")
            elif amount > balance:
                print("Not enough money!")
            else:
                balance = balance - amount
                other_balance = other_balance + amount
                print("Transfer successful!")
                print("Destination account:", account)
                print("Transfer amount:", amount)
                print("New balance:", balance)

        case "5":
            print("Destination balance:", other_balance)

        case "6":
            print("Thank you for using ATM!")
            break

        case _:
            print("Invalid choice!")


score = 0
last_score = 0
played = False

geo_questions = [
    "What is the capital of France?",
    "Which is the largest ocean?",
    "Which country has the most population?",
    "What is the capital of Japan?",
    "Which continent is Egypt in?",
    "Which is the largest country?",
    "What is the capital of Iran?",
    "Which river is the longest in Africa?",
    "Which country is famous for pyramids?",
    "Which continent is Australia in?"
]

geo_options = [
    "A. London  B. Paris  C. Rome  D. Berlin",
    "A. Atlantic  B. Indian  C. Pacific  D. Arctic",
    "A. India  B. Japan  C. Italy  D. Canada",
    "A. Beijing  B. Tokyo  C. Seoul  D. Bangkok",
    "A. Europe  B. Asia  C. Africa  D. America",
    "A. Russia  B. Germany  C. France  D. Spain",
    "A. Shiraz  B. Tehran  C. Tabriz  D. Isfahan",
    "A. Nile  B. Amazon  C. Thames  D. Rhine",
    "A. Brazil  B. Egypt  C. China  D. Turkey",
    "A. Asia  B. Europe  C. Australia  D. Africa"
]

geo_answers = ["B", "C", "A", "B", "C", "A", "B", "A", "B", "C"]

history_questions = [
    "Who was the first president of the USA?",
    "In which year did World War II end?",
    "Who built the pyramids of Egypt?",
    "Which civilization built Persepolis?",
    "Who was the first man on the Moon?",
    "In which year did World War I begin?",
    "Who was the founder of the Mongol Empire?",
    "Which ancient city was famous for its hanging gardens?",
    "Who discovered penicillin?",
    "Which empire was ruled by Cyrus the Great?"
]

history_options = [
    "A. Lincoln  B. Washington  C. Obama  D. Trump",
    "A. 1940  B. 1942  C. 1945  D. 1950",
    "A. Romans  B. Ancient Egyptians  C. Greeks  D. Persians",
    "A. Achaemenid  B. Roman  C. Greek  D. Ottoman",
    "A. Yuri Gagarin  B. Neil Armstrong  C. Einstein  D. Newton",
    "A. 1914  B. 1918  C. 1939  D. 1945",
    "A. Alexander  B. Genghis Khan  C. Caesar  D. Napoleon",
    "A. Athens  B. Babylon  C. Rome  D. Paris",
    "A. Newton  B. Fleming  C. Darwin  D. Galileo",
    "A. Roman  B. Achaemenid  C. Ottoman  D. Mongol"
]

history_answers = ["B", "C", "B", "A", "B", "A", "B", "B", "B", "B"]

menu = [
    "1. Start Quiz",
    "2. Show Score",
    "3. Show Rank",
    "4. Exit"
]

print("\n========== QUIZ GAME ==========")
for item in menu:
    print(item)

while True:
    choice = input("\nEnter your choice: ")

    match choice:
        case "1":
            print("\n1. Geography")
            print("2. History")
            category = input("Choose a category: ")

            score = 0

            if category == "1":
                print("\n--- Geography Quiz ---")
                for i in range(len(geo_questions)):
                    print("\n", i+1, ".", geo_questions[i])
                    print(geo_options[i])
                    answer = input("Your answer (A/B/C/D): ")
                    if answer == geo_answers[i] or answer == geo_answers[i].lower():
                        print("Correct!")
                        score = score + 10
                    else:
                        print("Wrong answer!")

            elif category == "2":
                print("\n--- History Quiz ---")
                for i in range(len(history_questions)):
                    print("\n", i+1, ".", history_questions[i])
                    print(history_options[i])
                    answer = input("Your answer (A/B/C/D): ")
                    if answer == history_answers[i] or answer == history_answers[i].lower():
                        print("Correct!")
                        score = score + 10
                    else:
                        print("Wrong answer!")

            else:
                print("Invalid category!")
                continue

            last_score = score
            played = True
            print("\n========== QUIZ RESULT ==========")
            print("Your final score:", score, "/ 100")

        case "2":
            if played:
                print("Your score:", last_score, "/ 100")
            else:
                print("You haven't played yet!")

        case "3":
            if played:
                if last_score >= 90:
                    print("Your rank: Excellent!")
                elif last_score >= 70:
                    print("Your rank: Very Good!")
                elif last_score >= 50:
                    print("Your rank: Good!")
                elif last_score >= 30:
                    print("Your rank: Average!")
                else:
                    print("Your rank: Beginner!")
            else:
                print("You haven't played yet!")

        case "4":
            print("Thank you for playing!")
            break

        case _:
            print("Invalid choice!")


total = 0
months = 0
registered = False

menu = [
    "1. Register Electricity Consumption",
    "2. Calculate Cost",
    "3. Show Consumption Status",
    "4. Exit"
]

print("\n========== ELECTRICITY SYSTEM ==========")
for item in menu:
    print(item)

while True:
    choice = input("\nEnter your choice: ")

    match choice:
        case "1":
            months = int(input("Enter number of months: "))
            total = 0
            for i in range(1, months + 1):
                consumption = float(input("Enter consumption of month: "))
                if consumption >= 0:
                    total = total + consumption
                else:
                    print("Invalid consumption!")
            registered = True
            print("Registration completed!")
            print("Total consumption:", total)

        case "2":
            if registered == False:
                print("Please register consumption first!")
                continue
            if total < 100:
                cost = total * 500
            elif total <= 300:
                cost = total * 1000
            else:
                cost = total * 1500
            print("Total consumption:", total)
            print("Electricity cost:", cost, "Toman")

        case "3":
            if registered == False:
                print("Please register consumption first!")
                continue
            print("Total consumption:", total)
            if total < 100:
                print("Consumption status: Low")
            elif total <= 300:
                print("Consumption status: Normal")
            else:
                print("Consumption status: High")

        case "4":
            print("Thank you!")
            break

        case _:
            print("Invalid choice!")


normal_price = 100000
vip_price = 200000
total_price = 0
total_tickets = 0
discount = 0

menu = [
    "1. Buy Normal Ticket",
    "2. Buy VIP Ticket",
    "3. Calculate Discount",
    "4. Show Invoice",
    "5. Exit"
]

print("\n========== CINEMA ==========")
for item in menu:
    print(item)

while True:
    choice = input("\nEnter your choice: ")

    match choice:
        case "1":
            count = int(input("Enter ticket quantity: "))
            if count > 0:
                price = normal_price * count
                total_price = total_price + price
                total_tickets = total_tickets + count
                print("Normal ticket purchased!")
                print("Price:", price)
            else:
                print("Invalid quantity!")

        case "2":
            count = int(input("Enter ticket quantity: "))
            if count > 0:
                price = vip_price * count
                total_price = total_price + price
                total_tickets = total_tickets + count
                print("VIP ticket purchased!")
                print("Price:", price)
            else:
                print("Invalid quantity!")

        case "3":
            if total_tickets > 5:
                discount = total_price * 15 / 100
                print("You got 15% discount!")
                print("Discount:", discount)
            else:
                discount = 0
                print("No discount!")
            final_price = total_price - discount
            print("Final price:", final_price)

        case "4":
            if total_tickets == 0:
                print("You haven't purchased any tickets!")
                continue
            if total_tickets > 5:
                discount = total_price * 15 / 100
            else:
                discount = 0
            final_price = total_price - discount
            print("\n========== INVOICE ==========")
            print("Total tickets:", total_tickets)
            print("Total price:", total_price)
            print("Discount:", discount)
            print("Final price:", final_price)
            print("=============================")

        case "5":
            print("Thank you for using Cinema!")
            break

        case _:
            print("Invalid choice!")


score = 0
last_score = 0
played = False

driving_questions = [
    "What does a red traffic light mean?",
    "What should you do before changing lanes?",
    "What does a yellow traffic light mean?",
    "What is the purpose of a seat belt?",
    "What should you do at a STOP sign?",
    "What should you do when an ambulance approaches with siren?",
    "What is the safe action in heavy rain?",
    "What should you do before reversing?",
    "What does a pedestrian crossing sign indicate?",
    "What should you do when approaching a school zone?"
]

driving_options = [
    ["A. Go", "B. Stop", "C. Turn right", "D. Speed up"],
    ["A. Use the mirror and signal", "B. Speed up", "C. Stop suddenly", "D. Honk"],
    ["A. Drive faster", "B. Stop if safe", "C. Park", "D. Turn left"],
    ["A. Save fuel", "B. Increase speed", "C. Protect passengers", "D. Improve visibility"],
    ["A. Slow down only", "B. Stop completely", "C. Speed up", "D. Ignore it"],
    ["A. Give way safely", "B. Race with it", "C. Block the road", "D. Ignore it"],
    ["A. Increase speed", "B. Keep distance and slow down", "C. Turn off headlights", "D. Drive close to others"],
    ["A. Check around the vehicle", "B. Close your eyes", "C. Speed up", "D. Honk continuously"],
    ["A. Parking area", "B. Pedestrian crossing", "C. Fuel station", "D. Highway"],
    ["A. Drive faster", "B. Slow down and watch for children", "C. Overtake everyone", "D. Ignore the signs"]
]

driving_answers = ["B", "A", "B", "C", "B", "A", "B", "A", "B", "B"]

menu = [
    "1. Start Exam",
    "2. Show Result",
    "3. Exit"
]

print("\n========== DRIVING TEST ==========")
for item in menu:
    print(item)

while True:
    choice = input("\nEnter your choice: ")

    match choice:
        case "1":
            score = 0
            print("\n========== EXAM QUESTIONS ==========")

            for i in range(len(driving_questions)):
                print("\n", i+1, ".", driving_questions[i])
                for opt in driving_options[i]:
                    print(opt)
                answer = input("Enter your answer (A/B/C/D): ")
                if answer == driving_answers[i] or answer == driving_answers[i].lower():
                    print("Correct answer!")
                    score = score + 2
                else:
                    print("Wrong answer!")

            last_score = score
            played = True
            print("\n========== EXAM FINISHED ==========")
            print("Your score:", score, "/ 20")
            if score >= 14:
                print("Congratulations! You passed!")
            else:
                print("Sorry! You failed!")

        case "2":
            if played:
                print("\n========== EXAM RESULT ==========")
                print("Your score:", last_score, "/ 20")
                if last_score >= 14:
                    print("Status: PASSED")
                else:
                    print("Status: FAILED")
            else:
                print("You haven't taken the exam yet!")

        case "3":
            print("Thank you!")
            break

        case _:
            print("Invalid choice!")


score = 0
last_score = 0
played = False

employment_questions = [
    "What is the capital of Iran?",
    "How many days are in a week?",
    "What is 10 * 5?",
    "Which language is used for web pages?",
    "What is the opposite of hot?",
    "How many months are in a year?",
    "What is 100 / 10?",
    "Which planet do we live on?",
    "What is the color of the sky on a clear day?",
    "What is 9 * 9?",
    "Which device is used to type?",
    "How many hours are in a day?",
    "What is the capital of France?",
    "What is 15 + 15?",
    "Which animal is known as the king of the jungle?"
]

employment_answers = [
    "tehran", "7", "50", "html", "cold", "12", "10",
    "earth", "blue", "81", "keyboard", "24", "paris", "30", "lion"
]

menu = [
    "1. Start Exam",
    "2. Show Result",
    "3. Restart",
    "4. Exit"
]

print("\n===== EMPLOYMENT EXAM =====")
for item in menu:
    print(item)

while True:
    choice = input("\nChoose an option: ")

    match choice:
        case "1":
            score = 0
            played = True

            for i in range(len(employment_questions)):
                print("\nQuestion", i+1)
                print(employment_questions[i])
                answer = input("Answer: ")
                if answer == employment_answers[i]:
                    print("Correct! +2 points")
                    score = score + 2
                else:
                    print("Wrong! -1 point")
                    score = score - 1

            last_score = score
            print("\nExam finished!")

        case "2":
            if played:
                print("Your Score:", last_score)
                if last_score > 20:
                    print("Result: Accepted")
                elif last_score >= 15:
                    print("Result: Needs Review")
                else:
                    print("Result: Rejected")
            else:
                print("You have not taken the exam yet.")

        case "3":
            score = 0
            last_score = 0
            played = False
            print("Exam restarted successfully!")

        case "4":
            print("Goodbye!")
            break

        case _:
            print("Invalid option!")


stock = 0
total_produced = 0
total_sold = 0
total_income = 0
total_cost = 0

menu = [
    "1. Produce Product",
    "2. Sell Product",
    "3. Check Inventory",
    "4. Calculate Income",
    "5. Calculate Production Cost",
    "6. Daily Report",
    "7. Exit"
]

print("\n========== FACTORY SYSTEM ==========")
for item in menu:
    print(item)

while True:
    choice = input("\nChoose an option: ")

    match choice:
        case "1":
            amount = int(input("How many products to produce? "))
            if amount > 0:
                stock = stock + amount
                total_produced = total_produced + amount
                total_cost = total_cost + amount * 50000
                print("Products produced successfully!")
            else:
                print("Invalid amount!")

        case "2":
            amount = int(input("How many products to sell? "))
            if amount <= 0:
                print("Invalid amount!")
            elif amount > stock:
                print("Not enough products in stock!")
            else:
                stock = stock - amount
                total_sold = total_sold + amount
                total_income = total_income + amount * 80000
                print("Products sold successfully!")

        case "3":
            print("Current Stock:", stock)

        case "4":
            print("Total Income:", total_income, "Toman")

        case "5":
            print("Total Production Cost:", total_cost, "Toman")

        case "6":
            print("\n===== DAILY REPORT =====")
            print("Total Produced:", total_produced)
            print("Total Sold:", total_sold)
            print("Current Stock:", stock)

            profit = total_income - total_cost
            print("\nTotal Income:", total_income)
            print("Total Cost:", total_cost)
            print("Profit/Loss:", profit)

            if profit > 0:
                print("Factory is profitable.")
            elif profit < 0:
                print("Factory has a loss.")
            else:
                print("Factory has no profit or loss.")

        case "7":
            print("Goodbye!")
            break

        case _:
            print("Invalid option!")


current_floor = 0
total_moves = 0

menu = [
    "1. Select Floor",
    "2. Show Current Floor",
    "3. Return to Floor Zero",
    "4. Exit"
]

print("\n========== ELEVATOR SYSTEM ==========")
for item in menu:
    print(item)

while True:
    choice = input("\nChoose an option: ")

    match choice:
        case "1":
            destination = int(input("Enter destination floor (0-10): "))
            if destination < 0 or destination > 10:
                print("Invalid floor!")
            elif destination > current_floor:
                for floor in range(current_floor + 1, destination + 1):
                    print("Moving up to floor:", floor)
                    total_moves = total_moves + 1
                current_floor = destination
                print("You reached floor", current_floor)
            elif destination < current_floor:
                for floor in range(current_floor - 1, destination - 1, -1):
                    print("Moving down to floor:", floor)
                    total_moves = total_moves + 1
                current_floor = destination
                print("You reached floor", current_floor)
            else:
                print("You are already on this floor.")

        case "2":
            print("Current Floor:", current_floor)

        case "3":
            if current_floor > 0:
                for floor in range(current_floor - 1, -1, -1):
                    print("Moving down to floor:", floor)
                    total_moves = total_moves + 1
                current_floor = 0
                print("Elevator returned to floor zero.")
            else:
                print("Elevator is already on floor zero.")

        case "4":
            print("Total Elevator Moves:", total_moves)
            print("Goodbye!")
            break

        case _:
            print("Invalid option!")
