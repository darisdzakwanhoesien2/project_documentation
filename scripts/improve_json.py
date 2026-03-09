import json
from pathlib import Path
from typing import Dict, List

BASE = Path("docs/esg_project/esg-birru")
OUT = BASE / "improved"
OUT.mkdir(exist_ok=True)

nodes = {}
edges = []


def add_node(node_id, node_type, **attrs):
    if node_id not in nodes:
        nodes[node_id] = {
            "id": node_id,
            "type": node_type,
            **attrs
        }


def add_edge(src, dst, relation):
    edges.append({
        "source": src,
        "target": dst,
        "relation": relation
    })


# -------------------------------
# LEVEL 1 — System
# -------------------------------
lvl1 = json.loads((BASE / "level_1.json").read_text())

system = lvl1["tier_1"]
system_id = f"system:{system['project_id']}"

add_node(
    system_id,
    "system",
    system_type=system["system_type"],
    purpose=system["primary_purpose"]
)

for role in system["intended_users"]:
    role_id = f"role:{role.lower().replace(' ', '_')}"
    add_node(role_id, "role", name=role)
    add_edge(system_id, role_id, "HAS_USER_ROLE")

for cap in system["core_capabilities"]:
    cap_id = f"capability:{cap.lower().replace(' ', '_')[:40]}"
    add_node(cap_id, "capability", description=cap)
    add_edge(system_id, cap_id, "HAS_CAPABILITY")


# -------------------------------
# LEVEL 2 — Pages
# -------------------------------
lvl2 = json.loads((BASE / "level_2.json").read_text())

for page in lvl2["pages"]:
    pid = f"page:{page['file']}"
    add_node(
        pid,
        "page",
        title=page["title"],
        intent=page["intent"]
    )
    add_edge(pid, system_id, "PART_OF_SYSTEM")

    for action in page["primary_actions"]:
        aid = f"action:{action}"
        add_node(aid, "action", name=action)
        add_edge(pid, aid, "PERFORMS_ACTION")


# -------------------------------
# LEVEL 3 — Modules & Functions
# -------------------------------
lvl3 = json.loads((BASE / "level_3.json").read_text())

for mod in lvl3["modules"]:
    mid = f"module:{mod['file'].replace('.py','')}"
    add_node(
        mid,
        "module",
        responsibility=mod["responsibility"]
    )

    for fn in mod["key_functions"]:
        fid = f"function:{fn}"
        add_node(fid, "function", name=fn)
        add_edge(mid, fid, "DEFINES_FUNCTION")


# -------------------------------
# LEVEL 4 — Data & Lineage
# -------------------------------
lvl4 = json.loads((BASE / "level_4.json").read_text())

for data_file, meta in lvl4["data_entities"].items():
    did = f"data:{data_file.replace('.json','')}"
    add_node(
        did,
        "data_entity",
        critical=meta["critical"],
        role=meta["role"]
    )

    for user in meta["used_by"]:
        if user.endswith(".py"):
            uid = f"module:{user.replace('.py','')}"
            add_edge(uid, did, "READS_OR_WRITES")


# -------------------------------
# LEVEL 5 — Traceability
# -------------------------------
lvl5 = json.loads((BASE / "level_5.json").read_text())

for page, info in lvl5["page_module_traceability"].items():
    pid = f"page:{page}"
    for mod in info["modules_used"]:
        mid = f"module:{mod.replace('.py','')}"
        add_edge(pid, mid, "USES_MODULE")

    for fn in info["functions_called"]:
        fid = f"function:{fn}"
        add_edge(pid, fid, "CALLS_FUNCTION")


# -------------------------------
# LEVEL 7 — Concepts & Risks
# -------------------------------
lvl7 = json.loads((BASE / "level_7.json").read_text())

for term, desc in lvl7["domain_glossary"].items():
    cid = f"concept:{term.lower().replace(' ', '_')}"
    add_node(cid, "concept", description=desc)

for gap in lvl7["documentation_gaps"]:
    gid = f"gap:{gap['target'].replace('/','_')}"
    add_node(gid, "documentation_gap", issue=gap["issue"])


# -------------------------------
# WRITE OUTPUT
# -------------------------------
(OUT / "graph_nodes.json").write_text(json.dumps(list(nodes.values()), indent=2))
(OUT / "graph_edges.json").write_text(json.dumps(edges, indent=2))

print("✅ Improved JSON generated:")
print(" - improved/graph_nodes.json")
print(" - improved/graph_edges.json")