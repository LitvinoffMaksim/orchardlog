# === Stage 17: Недельный отчёт ===
# Project: OrchardLog
orchard_log_report.py

from datetime import date, timedelta
from collections import defaultdict


def render_week_report(works, start: date) -> str:
    """Формирует текстовую таблицу работ за неделю."""
    header = "Дата | Дерево | Сорт | Участок | Работа"
    border = "-" * len(header)
    lines = [border, header, border]

    for day in range(7):
        current = start + timedelta(days=day)
        for tree_name, tree_sort, tree_section, work in works:
            if work.get("date") == current:
                row = f"{current.isoformat()} | {tree_name} | {tree_sort} | {tree_section} | {work.get('work', '')}"
                lines.append(row)
        if works and not any(w[3].get("date") == current for w in works):
            lines.append("")

    return "\n".join(lines)


def build_weekly_table(works, start: date) -> str:
    """Собирает недельный отчёт, группируя по дням."""
    grouped = defaultdict(list)

    for tree_name, tree_sort, tree_section, work in works:
        day = work.get("date")
        if start <= day <= start + timedelta(days=6):
            grouped[day].append((tree_name, tree_sort, tree_section, work.get("work", "")))

    lines = [render_week_report(grouped.get(start + timedelta(days=0), []), start)]
    return "\n".join(lines)


def summarize_week(works, start: date) -> str:
    """Выводит краткую статистику по неделе."""
    total = len(works)
    in_week = sum(1 for _, _, _, work in works if start <= work.get("date") <= start + timedelta(days=6))

    summary = (
        f"Недельный отчёт: с {start.isoformat()} по {start + timedelta(days=6)}.isoformat() |"
        f" Всего работ: {total} | За неделю: {in_week}"
    )
    return summary


if __name__ == "__main__":
    sample = [
        ("Яблоня", "Антоновка", "Север", {"date": date(2024, 1, 1), "work": "Обрезка"}),
        ("Груша", "Конференц", "Юг", {"date": date(2024, 1, 2), "work": "Прививка"}),
    ]
    print(summarize_week(sample, date(2024, 1, 1)))
    print(build_weekly_table(sample, date(2024, 1, 1)))
