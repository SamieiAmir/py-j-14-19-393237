



#
#products = ["Pen", "Pencil", "Notebook", "Eraser", "Ruler", "Sharpener"]
#prices = [10000, 5000, 40000, 8000, 12000, 15000]
#
#cart = []
#cart_count = []
#
#wallet = 500000
#total_buy = 0
#
#while True:
#
#    print("\n========== SHOP ==========")
#    print("1. Show Products")
#    print("2. Buy Product")
#    print("3. Show Cart")
#    print("4. Show Wallet")
#    print("5. Exit")
#
#    choice = int(input("Enter your choice: "))
#
#    match choice:
#
#        case 1:
#            print("\n===== PRODUCTS =====")
#
#            for i in range(len(products)):
#                print(products[i], "-", prices[i], "Toman")
#
#        case 2:
#            name = input("Enter product name: ")
#            count = int(input("Enter quantity: "))
#
#            if name in products and count > 0:
#
#                index = products.index(name)
#                price = prices[index] * count
#
#                if wallet >= price:
#
#                    wallet = wallet - price
#                    total_buy = total_buy + price
#
#                    if name in cart:
#                        cart_index = cart.index(name)
#                        cart_count[cart_index] = cart_count[cart_index] + count
#
#                    else:
#                        cart.append(name)
#                        cart_count.append(count)
#
#                    print("Purchase successful!")
#                    print("Total price:", price, "Toman")
#
#                else:
#                    print("Not enough money!")
#
#            else:
#                print("Product not found or invalid quantity!")
#
#        case 3:
#            print("\n===== SHOPPING CART =====")
#
#            if len(cart) == 0:
#                print("Your cart is empty")
#
#            else:
#                for i in range(len(cart)):
#                    print(cart[i], "-", cart_count[i])
#
#        case 4:
#            print("\nYour wallet:", wallet, "Toman")
#
#        case 5:
#            print("\n===== GOODBYE =====")
#            print("Total purchases:", total_buy, "Toman")
#            print("Remaining wallet:", wallet, "Toman")
#            break
#
#        case _:
#            print("Invalid choice!")
#
#
#





#balance = 5000000
#history = []
#amounts = []
#accounts = []
#while True:
#
#
#    print("\n========== ATM ==========")
#    print("1. Show Balance")
#    print("2. Deposit")
#    print("3. Withdraw")
#    print("4. Transfer Money")
#    print("5. Transaction History")
#    print("6. Exit")
#
#    choice = int(input("Enter your choice: "))
#
#    match choice:
#
#        case 1:
#            print("Your balance:", balance, "Toman")
#
#        case 2:
#            amount = int(input("Enter deposit amount: "))
#
#            if amount > 0:
#                balance = balance + amount
#
#                history.append("Deposit")
#                amounts.append(amount)
#                accounts.append("-")
#
#                print("Deposit successful!")
#                print("New balance:", balance)
#
#            else:
#                print("Invalid amount!")
#
#        case 3:
#            amount = int(input("Enter withdraw amount: "))
#
#            if amount > 0 and amount <= balance:
#                balance = balance - amount
#
#                history.append("Withdraw")
#                amounts.append(amount)
#                accounts.append("-")
#
#                print("Withdraw successful!")
#                print("New balance:", balance)
#
#            else:
#                print("Not enough money or invalid amount!")
#
#        case 4:
#            account = input("Enter destination account: ")
#            amount = int(input("Enter transfer amount: "))
#
#            if amount > 0 and amount <= balance:
#
#                balance = balance - amount
#
#                history.append("Transfer")
#                amounts.append(amount)
#                accounts.append(account)
#
#                print("Transfer successful!")
#                print("Destination account:", account)
#                print("New balance:", balance)
#
#            else:
#                print("Not enough money or invalid amount!")
#
#        case 5:
#            print("\n===== TRANSACTION HISTORY =====")
#
#            if len(history) == 0:
#                print("No transactions yet!")
#
#            else:
#                for i in range(len(history)):
#
#                    print(history[i], "-", amounts[i], "Toman")
#
#                    if history[i] == "Transfer":
#                        print("Account:", accounts[i])
#
#        case 6:
#            print("\n===== GOODBYE =====")
#            print("Final balance:", balance, "Toman")
#            break
#
#        case _:
#            print("Invalid choice!")
#




#score = 0
#played = False
#
#while True:
#
#    print("\n========== QUIZ GAME ==========")
#    print("1. Start Competition")
#    print("2. Show Score")
#    print("3. Show Rank")
#    print("4. Exit")
#
#    choice = int(input("Enter your choice: "))
#
#    match choice:
#
#        case 1:
#            print("\n1. Geography")
#            print("2. History")
#
#            subject = int(input("Choose subject: "))
#
#            if subject == 1:
#
#                questions = [
#                    "What is the capital of Iran?",
#                    "Which country has the Eiffel Tower?",
#                    "What is the largest country in the world?",
#                    "Which river passes through Egypt?",
#                    "What is the capital of Italy?",
#                    "Which country is famous for pyramids?",
#                    "How many continents are there?",
#                    "What is the capital of Germany?",
#                    "Which ocean is near California?",
#                    "Which country has the city of Istanbul?"
#                ]
#
#                options = [
#                    ["1. Tehran", "2. Shiraz", "3. Tabriz", "4. Isfahan"],
#                    ["1. Germany", "2. France", "3. Spain", "4. Italy"],
#                    ["1. China", "2. Canada", "3. Russia", "4. Brazil"],
#                    ["1. Amazon", "2. Nile", "3. Rhine", "4. Danube"],
#                    ["1. Rome", "2. Paris", "3. Madrid", "4. Berlin"],
#                    ["1. Japan", "2. Egypt", "3. Norway", "4. Canada"],
#                    ["1. Five", "2. Six", "3. Seven", "4. Eight"],
#                    ["1. Munich", "2. Hamburg", "3. Berlin", "4. Frankfurt"],
#                    ["1. Pacific", "2. Indian", "3. Arctic", "4. Atlantic"],
#                    ["1. Greece", "2. Turkey", "3. Iran", "4. Iraq"]
#                ]
#
#                answers = [1, 2, 3, 2, 1, 2, 3, 3, 1, 2]
#
#            elif subject == 2:
#
#                questions = [
#                    "Who was the first president of the United States?",
#                    "In which year did World War I begin?",
#                    "Who built the famous Taj Mahal?",
#                    "Which ancient civilization built the pyramids?",
#                    "Who was Napoleon?",
#                    "In which year did World War II begin?",
#                    "Where did the ancient Olympic Games begin?",
#                    "Who was the first man on the Moon?",
#                    "Which country built the Great Wall?",
#                    "Who was the first emperor of Rome?"
#                ]
#
#                options = [
#                    ["1. Abraham Lincoln", "2. George Washington", "3. John Adams", "4. Thomas Jefferson"],
#                    ["1. 1914", "2. 1918", "3. 1939", "4. 1945"],
#                    ["1. Akbar", "2. Shah Abbas", "3. Shah Jahan", "4. Napoleon"],
#                    ["1. Romans", "2. Egyptians", "3. Greeks", "4. Persians"],
#                    ["1. A French leader", "2. An English scientist", "3. A German king", "4. An Italian artist"],
#                    ["1. 1914", "2. 1920", "3. 1939", "4. 1945"],
#                    ["1. Italy", "2. Greece", "3. Egypt", "4. China"],
#                    ["1. Yuri Gagarin", "2. Neil Armstrong", "3. Albert Einstein", "4. Buzz Aldrin"],
#                    ["1. Japan", "2. India", "3. China", "4. Korea"],
#                    ["1. Julius Caesar", "2. Augustus", "3. Nero", "4. Constantine"]
#                ]
#
#                answers = [2, 1, 3, 2, 1, 3, 2, 2, 3, 2]
#
#            else:
#                print("Invalid subject!")
#                continue
#
#            score = 0
#            played = True
#
#            for i in range(len(questions)):
#
#                print("\nQuestion", i + 1)
#                print(questions[i])
#
#                for j in range(4):
#                    print(options[i][j])
#
#                answer = int(input("Enter your answer (1-4): "))
#
#                if answer == answers[i]:
#                    print("Correct answer!")
#                    score = score + 10
#
#                else:
#                    print("Wrong answer!")
#
#            print("\n========== RESULT ==========")
#            print("Your score:", score, "out of 100")
#
#        case 2:
#            if played == True:
#                print("Your score:", score, "out of 100")
#
#            else:
#                print("You have not played yet!")
#
#        case 3:
#            if played == True:
#
#                print("\n========== YOUR RANK ==========")
#
#                if score >= 90:
#                    print("Excellent!")
#
#                elif score >= 70:
#                    print("Very Good!")
#
#                elif score >= 50:
#                    print("Good!")
#
#                else:
#                    print("Needs Practice!")
#
#            else:
#                print("You have not played yet!")
#
#        case 4:
#            print("Thank you for playing!")
#            break
#
#        case _:
#            print("Invalid choice!")
#
#



#total = 0
#consumption = []
#
#while True:
#    print("\n====== ELECTRICITY SYSTEM ======")
#    print("1. Register Consumption")
#    print("2. Calculate Cost")
#    print("3. Show Consumption Status")
#    print("4. Exit")
#
#    choice = input("Enter your choice: ")
#
#    if choice == "1":
#        consumption = []
#        total = 0
#
#        months = int(input("Enter number of months: "))
#
#        for i in range(months):
#            amount = int(input("Enter monthly consumption: "))
#            consumption.append(amount)
#            total = total + amount
#
#        print("Consumption registered successfully!")
#
#    elif choice == "2":
#        if consumption == []:
#            print("Please register consumption first!")
#
#        else:
#            if total < 100:
#                price = 500
#            elif total <= 300:
#                price = 1000
#            else:
#                price = 1500
#
#            cost = total * price
#
#            print("Total consumption:", total)
#            print("Price per unit:", price)
#            print("Total cost:", cost, "Toman")
#
#    elif choice == "3":
#        if consumption == []:
#            print("No consumption registered!")
#
#        else:
#            for i in range(len(consumption)):
#                print("Month", i + 1, ":", consumption[i])
#
#            print("Total consumption:", total)
#
#            if total < 100:
#                print("Consumption status: Low")
#            elif total <= 300:
#                print("Consumption status: Medium")
#            else:
#                print("Consumption status: High")
#
#    elif choice == "4":
#        print("Goodbye!")
#        break
#
#    else:
#        print("Invalid choice!")
#
#


#normal_price = 100000
#vip_price = 200000
#
#total = 0
#discount = 0
#final_price = 0
#
#normal_count = 0
#vip_count = 0
#
#tickets = []
#
#while True:
#    print("\n====== CINEMA TICKET SYSTEM ======")
#    print("1. Buy Normal Ticket")
#    print("2. Buy VIP Ticket")
#    print("3. Calculate Discount")
#    print("4. Show Invoice")
#    print("5. Exit")
#
#    choice = input("Enter your choice: ")
#
#    if choice == "1":
#        count = int(input("Enter number of tickets: "))
#
#        normal_count = normal_count + count
#        price = count * normal_price
#        total = total + price
#        tickets.append(price)
#
#        print("Normal tickets purchased!")
#
#    elif choice == "2":
#        count = int(input("Enter number of tickets: "))
#
#        vip_count = vip_count + count
#        price = count * vip_price
#        total = total + price
#        tickets.append(price)
#
#        print("VIP tickets purchased!")
#
#    elif choice == "3":
#        if len(tickets) == 0:
#            print("No tickets purchased!")
#
#        else:
#            if normal_count + vip_count > 5:
#                discount = total * 15 / 100
#            else:
#                discount = 0
#
#            final_price = total - discount
#
#            print("Total tickets:", normal_count + vip_count)
#            print("Total price:", total)
#            print("Discount:", discount)
#            print("Final price:", final_price)
#
#    elif choice == "4":
#        if len(tickets) == 0:
#            print("No tickets purchased!")
#
#        else:
#            print("====== INVOICE ======")
#            print("Normal tickets:", normal_count)
#            print("VIP tickets:", vip_count)
#            print("Total tickets:", normal_count + vip_count)
#            print("Total price:", total)
#
#            if normal_count + vip_count > 5:
#                discount = total * 15 / 100
#            else:
#                discount = 0
#
#            final_price = total - discount
#
#            print("Discount:", discount)
#            print("Final price:", final_price)
#
#    elif choice == "5":
#        print("Goodbye!")
#        break
#
#    else:
#        print("Invalid choice!")
#


#questions = [
#    "1. What should you do at a STOP sign?",
#    "2. What does a red traffic light mean?",
#    "3. What should you do when entering a highway?",
#    "4. What does a triangular red sign mean?",
#    "5. What should you do near a school?",
#    "6. In countries driving on the right, where do you overtake?",
#    "7. What does a speed limit sign showing 50 mean?",
#    "8. What should you do at a priority sign?",
#    "9. What should you do near a railway crossing?"
#]
#
#options = [
#    ["Stop completely", "Slow down"],
#    ["Drive faster", "Stop"],
#    ["Give way to traffic", "Enter quickly"],
#    ["Warning", "Parking area"],
#    ["Increase speed", "Slow down"],
#    ["Left side", "Right side"],
#    ["Maximum speed is 80", "Maximum speed is 50"],
#    ["Follow priority rules", "Ignore other cars"],
#    ["Speed up", "Slow down and check"]
#]
#
#answers = ["1", "2", "1", "1", "2", "1", "2", "1", "2"]
#
#questions.append("10. What should you use in a tunnel?")
#options.append(["Headlights", "Horn"])
#answers.append("1")
#
#score = 0
#test_done = False
#
#while True:
#
#    print("\n===== DRIVING TEST =====")
#    print("1. Start Test")
#    print("2. Show Result")
#    print("3. Exit")
#
#    choice = input("Choose an option: ")
#
#    if choice == "1":
#
#        score = 0
#
#        for i in range(len(questions)):
#
#            print("\n" + questions[i])
#
#            for j in range(len(options[i])):
#                print(j + 1, options[i][j])
#
#            answer = input("Your answer: ")
#
#            if answer == answers[i]:
#                print("Correct!")
#                score += 2
#            else:
#                print("Wrong!")
#
#        test_done = True
#
#        print("\nFinal Score:", score)
#
#        if score >= 14:
#            print("You Passed!")
#        else:
#            print("You Failed!")
#
#    elif choice == "2":
#
#        if test_done:
#            print("Your Score:", score)
#
#            if score >= 14:
#                print("You Passed!")
#            else:
#                print("You Failed!")
#        else:
#            print("You have not taken the test yet!")
#
#    elif choice == "3":
#        print("Goodbye!")
#        break
#
#    else:
#        print("Invalid Choice!")
#


#questions = [
#    "1. What is the main purpose of teamwork?",
#    "2. Which skill helps you manage your time?",
#    "3. What should you do when you make a mistake at work?",
#    "4. What does communication mean?",
#    "5. Which program is commonly used to create documents?",
#    "6. What is the best way to solve a problem?",
#    "7. What does responsibility mean?",
#    "8. Which skill is important for a manager?",
#    "9. What should you do before starting a project?",
#    "10. What is the purpose of a resume?",
#    "11. What does punctuality mean?",
#    "12. How should you behave in a job interview?",
#    "13. What is customer service?",
#    "14. Why is learning new skills important?"
#]
#
#options = [
#    ["Working together", "Working alone", "Avoiding tasks", "Ignoring others"],
#    ["Planning tasks", "Wasting time", "Delaying work", "Ignoring deadlines"],
#    ["Hide it", "Blame others", "Accept and fix it", "Ignore it"],
#    ["Sharing information", "Avoiding people", "Working silently", "Giving orders"],
#    ["Microsoft Word", "Calculator", "Paint", "Notepad"],
#    ["Ignore it", "Think and find a solution", "Give up", "Blame others"],
#    ["Doing your duties", "Avoiding work", "Being late", "Ignoring rules"],
#    ["Leadership", "Laziness", "Carelessness", "Impatience"],
#    ["Make a plan", "Start without thinking", "Ignore the goal", "Waste time"],
#    ["Showing work experience", "Listing hobbies only", "Writing stories", "Showing pictures"],
#    ["Being on time", "Coming late", "Leaving early", "Taking long breaks"],
#    ["Be polite and prepared", "Be rude", "Ignore questions", "Arrive late"],
#    ["Helping customers", "Ignoring customers", "Avoiding questions", "Selling without help"],
#    ["To improve knowledge", "To avoid work", "To waste time", "To stop working"]
#]
#
#answers = [
#    "1", "1", "3", "1", "1",
#    "2", "1", "1", "1", "1",
#    "1", "1", "1", "1"
#]
#
#questions.append("15. What should you do when you disagree with a coworker?")
#options.append(["Argue loudly", "Ignore them", "Talk respectfully", "Stop working"])
#answers.append("3")
#
#score = 0
#test_done = False
#
#while True:
#
#    print("\n===== EMPLOYMENT EXAM SYSTEM =====")
#    print("1. Start Exam")
#    print("2. Show Result")
#    print("3. Restart Exam")
#    print("4. Exit")
#
#    choice = input("Choose an option: ")
#
#    if choice == "1":
#
#        score = 0
#
#        for i in range(len(questions)):
#
#            print("\n" + questions[i])
#
#            for j in range(len(options[i])):
#                print(j + 1, options[i][j])
#
#            answer = input("Your answer: ")
#
#            if answer == answers[i]:
#                print("Correct!")
#                score += 2
#            else:
#                print("Wrong!")
#                score -= 1
#
#        test_done = True
#
#        print("\nExam Finished!")
#        print("Your Score:", score)
#
#        if score > 20:
#            print("Status: Accepted")
#        elif score >= 15:
#            print("Status: Needs Review")
#        else:
#            print("Status: Rejected")
#
#    elif choice == "2":
#
#        if test_done:
#            print("\nYour Score:", score)
#
#            if score > 20:
#                print("Status: Accepted")
#            elif score >= 15:
#                print("Status: Needs Review")
#            else:
#                print("Status: Rejected")
#        else:
#            print("You have not taken the exam yet!")
#
#    elif choice == "3":
#
#        score = 0
#        test_done = False
#        print("Exam has been restarted!")
#
#    elif choice == "4":
#
#        print("Goodbye!")
#        break
#
#    else:
#        print("Invalid Choice!")
#




#questions = [
#    "What is the capital of Iran?",
#    "What is 5 + 7?",
#    "What is the largest planet in the Solar System?",
#    "What is Python?",
#    "What is 10 * 3?",
#    "What is the capital of France?",
#    "How many days are in a week?",
#    "What is 20 / 4?",
#    "Which animal is known as the king of the jungle?",
#    "How many elements make up water?",
#    "What is 15 - 6?",
#    "What does the Earth orbit?",
#    "How many minutes are in one hour?",
#    "What is the largest ocean in the world?",
#    "What is 8 * 8?"
#]
#
#answers = [
#    "Tehran", "12", "Jupiter", "Programming language",
#    "30", "Paris", "7", "5", "Lion",
#    "2", "9", "Sun", "60", "Pacific", "64"
#]
#
#score = 0
#finished = False
#
#while True:
#    print("\n===== Employee Recruitment Exam =====")
#    print("1. Start Exam")
#    print("2. Show Result")
#    print("3. Restart Exam")
#    print("4. Exit")
#
#    choice = input("Enter your choice: ")
#
#    if choice == "1":
#        score = 0
#
#        for i in range(len(questions)):
#            print("\nQuestion", i + 1, ":", questions[i])
#            user_answer = input("Your answer: ")
#
#            if user_answer.lower() == answers[i].lower():
#                print("Correct!")
#                score = score + 2
#            else:
#                print("Wrong!")
#                score = score - 1
#
#        finished = True
#        print("\nExam Completed!")
#
#    elif choice == "2":
#        if finished == True:
#            print("Your score:", score)
#
#            if score > 20:
#                print("Status: Accepted")
#            elif score >= 15:
#                print("Status: Needs Review")
#            else:
#                print("Status: Rejected")
#        else:
#            print("Please take the exam first.")
#
#    elif choice == "3":
#        score = 0
#        finished = False
#        print("Exam has been restarted.")
#
#    elif choice == "4":
#        print("Goodbye!")
#        break
#
#    else:
#        print("Invalid choice!")
#


#stock = 0
#
#total_produced = 0
#total_sold = 0
#
#total_cost = 0
#total_income = 0
#production_cost = 50000
#selling_price = 80000
#
#production_days = [0, 0, 0, 0, 0, 0, 0]
#sales_days = [0, 0, 0, 0, 0, 0, 0]
#
#while True:
#
#    choice = input("""
#========== FACTORY SYSTEM ==========
#
#1. Produce Product
#2. Sell Product
#
#3. Check Warehouse
#4. Calculate Income
#5. Calculate Production Cost
#6. Daily Report
#7. Exit
#Enter your choice: """)
#
#    if choice == "1":
#
#        quantity = int(input("Enter production quantity: "))
#        day = int(input("Enter day number (1-7): "))
#
#        if quantity > 0 and day >= 1 and day <= 7:
#
#            stock = stock + quantity
#
#            total_produced = total_produced + quantity
#
#            total_cost = total_cost + (quantity * production_cost)
#
#            production_days[day - 1] = production_days[day - 1] + quantity
#
#            print("Production completed successfully!")
#
#        else:
#            print("Invalid quantity or day!")
#
#    elif choice == "2":
#
#        quantity = int(input("Enter sales quantity: "))
#        day = int(input("Enter day number (1-7): "))
#
#        if day < 1 or day > 7:
#            print("Invalid day number!")
#
#        elif quantity <= 0:
#            print("Invalid quantity!")
#
#        elif quantity > stock:
#            print("Not enough products in warehouse!")
#
#        else:
#
#            stock = stock - quantity
#            total_sold = total_sold + quantity
#
#            total_income = total_income + (quantity * selling_price)
#
#            sales_days[day - 1] = sales_days[day - 1] + quantity
#
#            print("Sale completed successfully!")
#
#    elif choice == "3":
#
#        print("Current stock:", stock)
#
#    elif choice == "4":
#
#        print("Total income:", total_income, "Toman")
#
#    elif choice == "5":
#
#        print("Total production cost:", total_cost, "Toman")
#
#    elif choice == "6":
#
#        print("\n========== DAILY REPORT ==========")
#
#        for i in range(7):
#
#            daily_income = sales_days[i] * selling_price
#            daily_cost = production_days[i] * production_cost
#
#            daily_profit = daily_income - daily_cost
#
#            print("\nDay:", i + 1)
#            print("Produced:", production_days[i])
#            print("Sold:", sales_days[i])
#            print("Income:", daily_income)
#            print("Cost:", daily_cost)
#            print("Profit/Loss:", daily_profit)
#
#        print("\n========== FACTORY SUMMARY ==========")
#
#        print("Total Produced:", total_produced)
#        print("Total Sold:", total_sold)
#        print("Warehouse Stock:", stock)
#        print("Total Income:", total_income)
#        print("Total Cost:", total_cost)
#
#        profit = total_income - total_cost
#
#        print("Total Profit/Loss:", profit)
#
#        if profit > 0:
#            print("Factory Status: Profit")
#
#        elif profit < 0:
#            print("Factory Status: Loss")
#
#        else:
#            print("Factory Status: Balanced")
#
#    elif choice == "7":
#
#        print("Goodbye!")
#        break
#
#    else:
#        print("Invalid choice! Try again.")
#
#
#


#current_floor = 0
#total_moves = 0
#
#while True:
#
#    choice = input("""
#========== ELEVATOR SYSTEM ==========
#
#1. Select Floor
#2. Show Current Floor
#3. Return to Floor Zero
#4. Exit
#
#Enter your choice: """)
#
#    if choice == "1":
#
#        destination = int(input("Enter destination floor (0-10): "))
#
#        if destination < 0 or destination > 10:
#            print("Invalid floor! Please choose between 0 and 10.")
#
#        else:
#
#            if destination > current_floor:
#
#                for i in range(current_floor + 1, destination + 1):
#                    print("Elevator is moving to floor:", i)
#                    total_moves = total_moves + 1
#
#            elif destination < current_floor:
#
#                for i in range(current_floor - 1, destination - 1, -1):
#                    print("Elevator is moving to floor:", i)
#                    total_moves = total_moves + 1
#
#            else:
#                print("Elevator is already on this floor.")
#
#            current_floor = destination
#
#            print("Elevator arrived at floor:", current_floor)
#
#    elif choice == "2":
#
#        print("Current Floor:", current_floor)
#        print("Total Moves:", total_moves)
#
#    elif choice == "3":
#
#        if current_floor == 0:
#            print("Elevator is already on floor zero.")
#
#        else:
#
#            for i in range(current_floor - 1, -1, -1):
#                print("Elevator is moving to floor:", i)
#                total_moves = total_moves + 1
#
#            current_floor = 0
#
#            print("Elevator returned to floor zero.")
#
#    elif choice == "4":
#
#        print("Total Elevator Moves:", total_moves)
#        print("Goodbye!")
#        break
#
#    else:
#        print("Invalid choice!")



