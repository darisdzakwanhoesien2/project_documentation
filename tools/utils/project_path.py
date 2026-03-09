from pathlib import Path


def parse_project_path(project_arg: str) -> dict:
    project_path = Path(project_arg)

    return {
        "project_arg": project_arg,
        "project_path": project_path,
        "project_id": project_path.name,
        "cluster": project_path.parent.name if project_path.parent != Path(".") else None,
        "codebase_root": Path("codebase") / project_path,
        "output_root": Path("extracted") / project_path.name,
    }
