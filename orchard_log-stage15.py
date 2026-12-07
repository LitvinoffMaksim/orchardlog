# === Stage 15: Смена статуса ===
# Project: OrchardLog
ALLOWED_TRANSITIONS = {
    "seedling": {"seedling", "grafting_stage", "mature", "removed"},
    "grafting_stage": {"grafting_stage", "mature", "removed"},
    "mature": {"mature", "removed"},
    "removed": {"removed"},
}

VALID_STATUSES = set(ALLOWED_TRANSITIONS.keys())


class OrchardError(Exception):
    pass


class InvalidTransitionError(OrchardError):
    pass


class Tree:
    def __init__(self, name, variety, age, section):
        self.name = name
        self.variety = variety
        self.age = age
        self.section = section
        self.status = "seedling"
        self.status_history = []

    def change_status(self, new_status, reason):
        if new_status not in ALLOWED_TRANSITIONS.get(self.status, set()):
            raise InvalidTransitionError(
                f"Недопустимый переход: {self.status} -> {new_status}"
            )
        self.status = new_status
        self.status_history.append((new_status, reason))
        return self.status

    def __repr__(self):
        return f"Tree(name={self.name!r}, status={self.status!r})"


if __name__ == "__main__":
    tree = Tree("Дуб", "Дуб черешчатый", 3, "Северный")
    print("Статус до:", tree.status)
    tree.change_status("grafting_stage", "Начата прививка")
    print("После прививки:", tree.status)
    tree.change_status("mature", "Прививка прижилась")
    print("После созревания:", tree.status)
    tree.change_status("removed", "Срублено")
    print("После удаления:", tree.status)
    print("История:", tree.status_history)
