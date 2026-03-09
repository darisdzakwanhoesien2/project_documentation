def calculate_spread(market_price, broker):
    spread = broker["spread"]
    if spread["type"] == "percentage":
        return market_price * spread["avg_pct"] / 100
    return spread["avg_value"]


def calculate_fee(value, broker):
    fees = broker["fees"]
    if fees["type"] == "percentage":
        fee = value * fees["value_pct"] / 100
        return max(fee, fees.get("min_fee", 0))
    return fees["value"]


def execute_trade(
    action,
    market_price,
    quantity,
    broker
):
    spread_cost = calculate_spread(market_price, broker)

    if action == "BUY":
        execution_price = market_price + spread_cost
    else:
        execution_price = market_price - spread_cost

    gross = execution_price * quantity
    fee = calculate_fee(gross, broker)

    return {
        "execution_price": round(execution_price, 4),
        "spread_cost": round(spread_cost * quantity, 2),
        "broker_fee": round(fee, 2),
        "gross_value": round(gross, 2),
        "net_value": round(gross - fee if action == "SELL" else gross + fee, 2)
    }