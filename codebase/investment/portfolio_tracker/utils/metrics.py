import pandas as pd

def compute_pnl(trades):
    df = pd.DataFrame(trades)
    if df.empty:
        return df

    df["signed_value"] = df.apply(
        lambda r: -r["net_value"] if r["action"] == "BUY" else r["net_value"],
        axis=1
    )

    return df.groupby("broker_id")["signed_value"].sum().reset_index()

def cost_leakage(trades):
    df = pd.DataFrame(trades)
    if df.empty:
        return df

    return df.groupby("broker_id")[["broker_fee", "spread_cost"]].sum().reset_index()
