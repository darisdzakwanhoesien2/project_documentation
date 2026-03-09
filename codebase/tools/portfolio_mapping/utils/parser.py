import re
import json

def parse_to_json(text: str):
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    result = {
        "domain": None,
        "focus": None,
        "subdomains": []
    }

    current_subdomain = None

    for line in lines:
        # Detect main domain
        if "Computer Vision" in line:
            result["domain"] = "Computer Vision"

        # Detect focus
        if line.startswith("Focus:"):
            result["focus"] = line.replace("Focus:", "").strip()

        # Detect subdomain (emoji + text)
        elif re.match(r"^[^\w\s]+", line):
            subdomain_name = re.sub(r"^[^\w]+", "", line).strip()
            current_subdomain = {
                "name": subdomain_name,
                "items": []
            }
            result["subdomains"].append(current_subdomain)

        # Detect items with IDs
        elif "(" in line and ")" in line:
            title = re.sub(r"\(.*?\)", "", line).strip()
            ids = re.findall(r"\d+", line)
            ids = [int(i) for i in ids]

            if current_subdomain:
                current_subdomain["items"].append({
                    "title": title,
                    "ids": ids
                })

    return result