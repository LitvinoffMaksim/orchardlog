# === Stage 9: Группировка ===
# Project: OrchardLog
from collections import Counter


def group_by_variety(trees):
    """Группирует список деревьев по сорту и считает количество в каждой группе."""
    counts = Counter(tree["sорт"] for tree in trees)
    return dict(sorted(counts.items(), key=lambda item: item[0]))


def group_by_variety_with_details(trees):
    """Группирует деревья по сорту и возвращает детали каждой группы."""
    grouped = {}
    for tree in trees:
        variety = tree["sорт"]
        entry = grouped.setdefault(variety, {"count": 0, "trees": []})
        entry["count"] += 1
        entry["trees"].append(tree)
    return grouped


if __name__ == "__main__":
    sample_trees = [
        {"name": "Дуб 1", "variety": "Дуб черешчатый", "age": 5, "plot": "Север"},
        {"name": "Яблоня 1", "variety": "Антоновка", "age": 3, "plot": "Юг"},
        {"name": "Яблоня 2", "variety": "Богатырь", "age": 7, "plot": "Юг"},
        {"name": "Дуб 2", "variety": "Дуб черешчатый", "age": 10, "plot": "Запад"},
    ]

    print("Группировка по сорту:")
    for variety, details in group_by_variety_with_details(sample_trees).items():
        print(f"  {variety}: {details['count']} деревьев")
