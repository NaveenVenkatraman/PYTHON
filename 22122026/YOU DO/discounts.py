# Q3: discount module
DISCOUNT_LIMIT = 1000


def final_price(amount):
    if amount >= DISCOUNT_LIMIT:
        return amount * 0.90
    return amount
