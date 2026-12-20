


product_names = ["jacket", "t-shirt", "pants", "hoodie", "socks"]
product_prices = [150000, 50000, 80000, 100000, 40000]


def show_products():
    print("\n--- Products ---")

    for i in range(len(product_names)):
        print(product_names[i], "-", product_prices[i])
