def validate_system(state, users):
    warnings = []

    # Asset coverage
    for asset, info in state["custodian"]["assets"].items():
        total_user_exposure = sum(
            u["exposure"].get(asset, {}).get("quantity", 0)
            for u in users["users"].values()
        )
        if info["quantity"] < total_user_exposure:
            warnings.append(
                f"Asset shortfall: {asset} "
                f"custodian={info['quantity']} "
                f"user_exposure={total_user_exposure}"
            )

    # Cash checks
    if state["custodian"]["cash"] < 0:
        warnings.append("Custodian cash is negative")

    for name, u in users["users"].items():
        if u["cash"] < 0:
            warnings.append(f"User {name} cash is negative")

    return warnings
