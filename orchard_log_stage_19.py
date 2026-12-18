# === Stage 19: Скользящее среднее ===
# Project: OrchardLog
from collections import deque
from statistics import mean


class OrchardMetric:
    """Скользящее среднее по числовому показателю дерева."""

    def __init__(self, window):
        if window < 1:
            raise ValueError("окно должно быть не меньше 1")
        self.window = window
        self._values = deque(maxlen=window)

    def add(self, value):
        self._values.append(value)
        return self.calculate()

    def calculate(self):
        if not self._values:
            return None
        return mean(self._values)


def build_metric_series(records, key, window):
    """Собрать историю показателя и скользящие средние.

    records: список словарей с числовым показателем по ключу.
    Возвращает список кортежей (значение, скользящее_среднее).
    """
    metric = OrchardMetric(window)
    series = []
    for record in records:
        value = record[key]
        metric.add(value)
        series.append((value, metric.calculate()))
    return series


if __name__ == "__main__":
    данные = [
        {"год": 2023, "площадь_уроая": 12},
        {"год": 2024, "площадь_уроая": 18},
        {"год": 2025, "площадь_уроая": 15},
        {"год": 2026, "площадь_уроая": 20},
        {"год": 2027, "площадь_уроая": 22},
    ]

    window = 3
    for год, площадь, среднее in build_metric_series(
        данные, "площадь_уроая", window
    ):
        print(f"{год}: {площадь} (скользящее: {среднее})")
