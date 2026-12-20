import cinema

def show_invoice():
    if cinema.total_tickets == 0:
        print("You haven't purchased any tickets!")
        return

    if cinema.total_tickets > 5:
        cinema.discount = cinema.total_price * 15 / 100
    else:
        cinema.discount = 0

    final_price = cinema.total_price - cinema.discount

    print("\n========== INVOICE ==========")
    print("Total tickets:", cinema.total_tickets)
    print("Total price:", cinema.total_price)
    print("Discount:", cinema.discount)
    print("Final price:", final_price)
    print("=============================")
