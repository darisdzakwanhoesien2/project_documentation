def summarize_node(node: dict):
    summary = {
        "name": node.get("name"),
        "type": node.get("type"),
        "typeVersion": node.get("typeVersion"),
        "id": node.get("id"),
        "credentials": list(node.get("credentials", {}).keys()),
        "parameters": {},
        "code": None,
    }

    params = node.get("parameters", {})

    # Extract common parameters
    for key in ["url", "operation", "maxItems", "fieldToSplitOut", "batchSize"]:
        if key in params:
            summary["parameters"][key] = params[key]

    # Extract JS code if present
    if "jsCode" in params:
        summary["code"] = params["jsCode"]

    return summary