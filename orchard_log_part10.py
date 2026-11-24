# === Stage 10: Быстрые фильтры ===
# Project: OrchardLog
import datetime


def _parse_date(value):
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, str):
        for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
            try:
                return datetime.datetime.strptime(value.strip(), fmt).date()
            except ValueError:
                continue
    return None


def _days_until(target_date, today):
    return (target_date - today).days


def today_records(trees):
    result = []
    for tree in trees:
        deadline = _parse_date(tree.get("deadline"))
        if deadline is not None and deadline == today:
            result.append(tree)
    return result


def this_week_records(trees, today=None):
    if today is None:
        today = datetime.date.today()
    monday = today - datetime.timedelta(days=today.weekday())
    sunday = monday + datetime.timedelta(days=6)
    result = []
    for tree in trees:
        deadline = _parse_date(tree.get("deadline"))
        if deadline is not None and monday <= deadline <= sunday:
            result.append(tree)
    return result


def overdue_records(trees, today=None):
    if today is None:
        today = datetime.date.today()
    result = []
    for tree in trees:
        deadline = _parse_date(tree.get("deadline"))
        if deadline is not None and _days_until(deadline, today) < 0:
            result.append(tree)
    return result


def filter_records(trees, mode):
    if mode == "today":
        return today_records(trees)
    if mode == "this_week":
        return this_week_records(trees)
    if mode == "overdue":
        return overdue_records(trees)
    return []
