# === Stage 14: Статусы записей ===
# Project: OrchardLog
from __future__ import annotations


LIFE_CYCLE = (
    "seedling",
    "sapling",
    "young",
    "mature",
    "old",
    "dormant",
    "dead",
)


ALLOWED_TRANSITIONS = {
    "seedling": {"seedling", "sapling"},
    "sapling": {"sapling", "young", "seedling"},
    "young": {"young", "mature", "sapling"},
    "mature": {"mature", "young", "old"},
    "old": {"old", "mature"},
    "dormant": {"dormant", "mature", "dead"},
    "dead": {"dead"},
}


def is_valid_transition(current: str, target: str) -> bool:
    return target in ALLOWED_TRANSITIONS.get(current, set())


def describe_transition(current: str, target: str) -> str:
    if current == target:
        return "без изменений"
    if not is_valid_transition(current, target):
        return f"запрещённый переход из {current} в {target}"
    return f"{current} -> {target}"
