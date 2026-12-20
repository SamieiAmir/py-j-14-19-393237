

cart_products = []
cart_counts = []


def show_cart():
    print("\n--- Shopping Cart ---")

    if len(cart_products) == 0:
        print("Cart is empty!")

    else:
        for i in range(len(cart_products)):
            print(cart_products[i], ":", cart_counts[i])
