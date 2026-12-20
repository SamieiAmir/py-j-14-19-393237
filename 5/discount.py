import cinema

def calculate_discount():
    if cinema.total_tickets > 5:
        cinema.discount = cinema.total_price * 15 / 100
        print("You got 15% discount!")
        print("Discount:", cinema.discount)
    else:
        cinema.discount = 0
        print("No discount!")

    final_price = cinema.total_price - cinema.discount
    print("Final price:", final_price)
