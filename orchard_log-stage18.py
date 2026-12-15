# === Stage 18: Месячный отчёт ===
# Project: OrchardLog
import calendar
from datetime import datetime

MONTHS = ("январь", "февраль", "март", "апрель", "май", "июнь",
          "июль", "август", "сентябрь", "октябрь", "ноябрь", "декабрь")


def month_name(month_number):
    return MONTHS[month_number - 1]


def parse_date(date_string):
    return datetime.strptime(date_string, "%Y-%m-%d")


def get_month_works(all_works, year, month):
    result = []
    for work in all_works:
        work_date = parse_date(work["date"])
        if work_date.year == year and work_date.month == month:
            result.append(work)
    return result


def sum_numeric_field(works, field):
    total = 0
    for work in works:
        if field in work and work[field]:
            total += work[field]
    return total


def compare_with_previous_month(current_works, previous_works):
    current_count = len(current_works)
    previous_count = len(previous_works)
    if previous_count == 0:
        if current_count == 0:
            return "Нет данных ни в этом, ни в прошлом месяце"
        return "В прошлый месяц работ не было, в этом — " + str(current_count) + " шт."
    difference = current_count - previous_count
    if difference > 0:
        change_word = "больше"
    elif difference < 0:
        change_word = "меньше"
    else:
        change_word = "равно"
    return "Работ в этом месяце на " + str(abs(difference)) + " шт. " + change_word + " на прошлый"


def generate_month_report(all_works, year, month):
    current_works = get_month_works(all_works, year, month)
    previous_month = month - 1
    if previous_month == 0:
        previous_month = 12
        year -= 1
    previous_works = get_month_works(all_works, year, previous_month)

    report_lines = []
    report_lines.append("Отчёт за " + month_name(month) + " " + str(year))
    report_lines.append("Всего выполнено работ: " + str(len(current_works)))

    numeric_fields = ["duration_minutes", "yield_kg"]
    for field in numeric_fields:
        if any(field in work for work in current_works):
            field_total = sum_numeric_field(current_works, field)
            report_lines.append("Сумма показателя '" + field + "': " + str(field_total))

    comparison = compare_with_previous_month(current_works, previous_works)
    report_lines.append("Сравнение с прошлым месяцем: " + comparison)
    return "\n".join(report_lines)


if __name__ == "__main__":
    sample_works = [
        {"date": "2024-05-05", "type": "обрезка", "duration_minutes": 90},
        {"date": "2024-05-12", "type": "прививка", "yield_kg": 10},
        {"date": "2024-05-20", "type": "урожай", "yield_kg": 25},
        {"date": "2024-04-10", "type": "полив", "duration_minutes": 30},
        {"date": "2024-06-01", "type": "обрезка", "duration_minutes": 60},
    ]

    print(generate_month_report(sample_works, 2024, 5))
