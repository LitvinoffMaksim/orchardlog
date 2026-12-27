# === Stage 22: Топ записей ===
# Project: OrchardLog
from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True, order=True)
class OrchardTree:
    name: str
    variety: str
    age: int
    plot: str


def _extract_key(record: object, metric: str) -> object:
    if metric == "age":
        return getattr(record, "age", 0)
    if metric in ("name", "variety", "plot"):
        return getattr(record, metric, "")
    if metric == "date":
        return getattr(record, "date", None)
    return getattr(record, metric, 0)


def top_n_trees(
    trees: Iterable[object],
    metric: str,
    n: int,
    *,
    reverse: bool = False,
    key_builder: Callable[[object], object] | None = None,
) -> list[object]:
    if n < 0:
        raise ValueError("n должен быть неотрицательным")
    if not key_builder:
        key_builder = _extract_key
    return sorted(
        trees,
        key=key_builder,
        reverse=reverse,
    )[: n + 1] if n > 0 else []


def top_n_trees_with_dates(
    trees: Iterable[object],
    metric: str,
    n: int,
    *,
    reverse: bool = False,
) -> list[object]:
    if n < 0:
        raise ValueError("n должен быть неотрицательным")
    key_builder = _extract_key
    if metric == "date":
        return sorted(
            trees,
            key=lambda record: getattr(record, "date", None),
            reverse=reverse,
        )[: n + 1] if n > 0 else []
    return sorted(
        trees,
        key=key_builder,
        reverse=reverse,
    )[: n + 1] if n > 0 else []


def top_n_trees_by_activity(trees: Iterable[OrchardTree], n: int) -> list[OrchardTree]:
    return sorted(
        trees,
        key=lambda tree: tree.age,
        reverse=True,
    )[: n + 1] if n > 0 else []


if __name__ == "__main__":
    demo_trees = [
        OrchardTree("Дуб", "Дуб черешчатый", 120, "Северный"),
        OrchardTree("Яблоня", "Антоновка", 45, "Центральный"),
        OrchardTree("Груша", "Бычье сердце", 20, "Южный"),
        OrchardTree("Слива", "Ренклод", 30, "Центральный"),
    ]
    print(top_n_trees_by_activity(demo_trees, 2))
    print(
        top_n_trees(
            demo_trees,
            "plot",
            2,
            reverse=True,
        )
    )
