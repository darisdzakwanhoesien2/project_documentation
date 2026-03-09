from datetime import datetime, timedelta

def cooldown_ok(last_trade_date, cooldown_days):
    delta = datetime.today() - datetime.fromisoformat(last_trade_date)
    return delta.days >= cooldown_days


def can_reenter(last_exit_price, current_price, drop_pct):
    drop = (last_exit_price - current_price) / last_exit_price * 100
    return drop >= drop_pct