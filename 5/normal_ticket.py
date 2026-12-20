import cinema

def buy_normal_ticket():
    count = int(input("Enter ticket quantity: "))

    if count > 0:
        price = cinema.normal_price * count
        cinema.total_price = cinema.total_price + price
        cinema.total_tickets = cinema.total_tickets + count
        print("Normal ticket purchased!")
        print("Price:", price)
    else:
        print("Invalid quantity!")
