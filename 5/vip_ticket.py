import cinema

def buy_vip_ticket():
    count = int(input("Enter ticket quantity: "))

    if count > 0:
        price = cinema.vip_price * count
        cinema.total_price = cinema.total_price + price
        cinema.total_tickets = cinema.total_tickets + count
        print("VIP ticket purchased!")
        print("Price:", price)
    else:
        print("Invalid quantity!")
