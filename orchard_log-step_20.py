# === Stage 20: Аномальные значения ===
# Project: OrchardLog
def detect_anomaly(tree: dict) -> float:
    """
    Выявление аномального значения числового поля дерева простым
    статистическим методом (метод Z-оценки).

    На вход подается словарь, содержащий числовое поле (например
    «возраст»), а также список значений этого поля для всех деревьев.
    Возвращается значение поля, которое считается аномальным.

    Аномалия определяется как отклонение, модуль Z которого превышает
    порог (по умолчанию 3). Метод основан на подсчете среднего и
    стандартного отклонения выборки.

    Если аномалия не обнаружена или в выборке недостаточно данных
    для расчета, функция возвращает None.
    """
    field = "age"
    values = tree.get("ages", [])

    if len(values) < 2:
        return None

    mean = sum(values) / len(values)
    variance = sum((value - mean) ** 2 for value in values) / len(values)
    std_dev = variance ** 0.5

    if std_dev == 0:
        return None

    for value in values:
        z_score = abs((value - mean) / std_dev)
        if z_score > 3:
            return value

    return None


def find_anomaly(tree: dict, field: str = "age", threshold: float = 3.0) -> float:
    """
    Поиск аномального значения в указанном числовом поле дерева.

    Для расчета статистик используется список значений поля, хранящийся
    в словаре под ключом «ages». Порог отклонения Z настраивается
    параметром threshold.

    Возвращается аномальное значение поля, либо None при отсутствии
    аномалии или недостаточном объеме выборки.
    """
    values = tree.get("ages", [])

    if len(values) < 2:
        return None

    mean = sum(values) / len(values)
    variance = sum((value - mean) ** 2 for value in values) / len(values)
    std_dev = variance ** 0.5

    if std_dev == 0:
        return None

    for value in values:
        z_score = abs((value - mean) / std_dev)
        if z_score > threshold:
            return value

    return None


if __name__ == "__main__":
    sample_tree = {
        "name": "Яблоня",
        "ages": [3, 4, 5, 6, 7, 8, 9, 10, 150],
    }

    anomaly = detect_anomaly(sample_tree)
    print("Обнаруженное аномальное значение:", anomaly)

    custom_anomaly = find_anomaly(sample_tree, threshold=2.0)
    print("Аномальное значение с порогом 2.0:", custom_anomaly)
