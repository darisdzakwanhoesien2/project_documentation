def parse_workflow(data: dict):
    return {
        "name": data.get("name"),
        "active": data.get("active", False),
        "nodes": data.get("nodes", []),
        "connections": data.get("connections", {}),
        "settings": data.get("settings", {}),
        "meta": data.get("meta", {}),
    }