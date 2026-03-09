def buy_signal(price, buy_low, buy_high):
    return buy_low <= price <= buy_high

# def sell_signal(price, target, stop):
#     return price >= target or price <= stop
def sell_signal(price, target, stop):
    if target is not None and price >= target:
        return True
    if stop is not None and price <= stop:
        return True
    return False
