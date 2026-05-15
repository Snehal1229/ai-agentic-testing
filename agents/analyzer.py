def analyze_products(products):

    below_1000 = []
    above_1000 = []
    free_products = []

    for product in products:

        price = product["price"]

        if price == 0:
            free_products.append(product)

        elif price < 1000:
            below_1000.append(product)

        else:
            above_1000.append(product)

    return {
        "below_1000": len(below_1000),
        "above_1000": len(above_1000),
        "free_products": len(free_products)
    }
