# === Stage 21: Серии по дням ===
# Project: OrchardLog
from collections import defaultdict


class DaySeries:
    """Серия подряд идущих дней с действиями над одним деревом.

    Серию формируют работы, привязанные к дереву, даты которых
    образуют непрерывный отрезок без пропусков.
    """

    def __init__(self, tree_name, start_date, end_date):
        self.tree_name = tree_name
        self.start_date = start_date
        self.end_date = end_date
        self.count = 0

    def add(self, date):
        """Добавить дату действия к серии.

        Если дата продолжается текущий отрезок, он удлиняется.
        Иначе завершается текущая серия и начинается новая.
        """
        if self.count == 0:
            self.start_date = date
            self.end_date = date
        elif date == self.end_date + timedelta(days=1):
            self.end_date = date
        else:
            new_series = DaySeries(self.tree_name, date, date)
            self._series.append(new_series)
            self.end_date = self.start_date
            self = new_series
        self.count += 1
        return self

    def split_series(self):
        """Разбить на отдельные серии и вернуть список."""
        return self._series if self._series else [self]


def _timedelta(days):
    """Минимальный объект для арифметики с датами."""
    return __import__("datetime").timedelta(days=days)


def build_series(works_by_tree):
    """Собрать все серии подряд идущих дней из действий.

    works_by_tree — словарь {название_дерева: [datetime, ...]}.
    Возвращает список DaySeries.
    """
    result = []
    for tree_name, dates in works_by_tree.items():
        sorted_dates = sorted(dates)
        series_list = []
        for date in sorted_dates:
            series = series_list[-1] if series_list else DaySeries(tree_name, date, date)
            series.add(date)
            series_list.append(series)
        result.extend(series.split_series())
    return result


if __name__ == "__main__":
    works = {
        "Яблоня": [
            __import__("datetime").date(2024, 3, 1),
            __import__("datetime").date(2024, 3, 2),
            __import__("datetime").date(2024, 3, 3),
            __import__("datetime").date(2024, 3, 10),
        ],
        "Груша": [
            __import__("datetime").date(2024, 4, 1),
            __import__("datetime").date(2024, 4, 2),
        ],
    }
    for series in build_series(works):
        print(f"Дерево: {series.tree_name}, дней: {series.count}, "
              f"с {series.start_date} по {series.end_date}")
