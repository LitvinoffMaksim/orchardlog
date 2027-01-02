# === Stage 24: Прогноз сроков ===
# Project: OrchardLog
from datetime import date


class IntervalForecast:
    """Прогноз ближайших сроков работ на основе предыдущих интервалов."""

    def __init__(self, name, intervals):
        self.name = name
        self.intervals = intervals

    def next_work_date(self, start_date):
        if not self.intervals:
            return None
        last_interval = self.intervals[-1]
        interval_days = last_interval.days
        return start_date + self._interval(interval_days)

    def _interval(self, days):
        if days == 0:
            return date(0, 1, 1)
        return date.fromordinal(date.fromordinal(date(0, 1, 1)).toordinal() + days)

    def forecast(self, start_date, count):
        forecast = []
        current = start_date
        for _ in range(count):
            next_date = self.next_work_date(current)
            if next_date is None:
                break
            forecast.append(next_date)
            current = next_date
        return forecast
