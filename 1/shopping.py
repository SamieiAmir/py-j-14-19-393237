


import products
import cart
import wallet


def buy_product():

    product = input("Enter product name: ")
    count = int(input("Enter quantity: "))

    if count <= 0:
        print("Invalid quantity!")
        return

    found = False

    for i in range(len(products.product_names)):

        if product == products.product_names[i]:
            price = products.product_prices[i] * count
            found = True
            break

    if found == False:
        print("Product not found!")
        return

    if wallet.wallet >= price:

        existing_index = -1

        for i in range(len(cart.cart_products)):

            if cart.cart_products[i] == product:
                existing_index = i
                break

        if existing_index == -1 and len(cart.cart_products) >= 3:
            print("Cart is full!")
            return

        wallet.wallet = wallet.wallet - price
        wallet.total_buy = wallet.total_buy + price

        if existing_index != -1:
            cart.cart_counts[existing_index] += count

        else:
            cart.cart_products.append(product)
            cart.cart_counts.append(count)

        print("Purchase successful!")

    else:
        print("Not enough money!")
