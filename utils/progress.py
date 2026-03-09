def compute_progress(checklist: dict):
    total = len(checklist)
    completed = sum(1 for v in checklist.values() if v)
    percent = int((completed / total) * 100) if total else 0
    return completed, total, percent