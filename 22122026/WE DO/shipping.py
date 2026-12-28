# Q7: shared shipping rules
BASE_FEE = 40


def shipping_fee(weight_kg):
    return BASE_FEE + 12 * weight_kg
