# === Stage 11: Поиск дубликатов ===
# Project: OrchardLog
from datetime import date


def _normalize_text(value):
    if value is None:
        return ""
    return str(value).strip().lower()


def _normalize_number(value):
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def normalize_tree(tree):
    return {
        "name": _normalize_text(tree.get("name")),
        "variety": _normalize_text(tree.get("variety")),
        "age": _normalize_number(tree.get("age")),
        "section": _normalize_text(tree.get("section")),
    }


def find_duplicate_trees(trees):
    seen = {}
    duplicates = []
    for tree in trees:
        key = normalize_tree(tree)
        if key not in seen:
            seen[key] = tree
        else:
            duplicates.append(tree)
    return duplicates


def has_duplicate_trees(trees):
    return len(find_duplicate_trees(trees)) > 0


def remove_duplicate_trees(trees):
    seen = set()
    result = []
    for tree in trees:
        key = normalize_tree(tree)
        if key not in seen:
            seen.add(key)
            result.append(tree)
    return result
