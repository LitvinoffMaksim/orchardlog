# === Stage 12: Массовое обновление ===
# Project: OrchardLog
from datetime import date


class Orchard:
    def __init__(self, name, variety, age, section):
        self.name = name
        self.variety = variety
        self.age = age
        self.section = section


class OrchardLog:
    def __init__(self):
        self._trees = []

    def add_tree(self, tree):
        self._trees.append(tree)

    def batch_update(self, predicate, mutator):
        preview = [t for t in self._trees if predicate(t)]
        if not preview:
            return 0
        for tree in preview:
            mutator(tree)
        return len(preview)

    def preview(self, predicate):
        return [t for t in self._trees if predicate(t)]


if __name__ == "__main__":
    orchard = OrchardLog()
    orchard.add_tree(Orchard("Яблоня 1", "Антоновка", 5, "Север"))
    orchard.add_tree(Orchard("Яблоня 2", "Босkoop", 3, "Север"))
    orchard.add_tree(Orchard("Груша", "Конференция", 7, "Юг"))

    def is_old(tree):
        return tree.age >= 5

    def set_section(tree):
        tree.section = "Запад"

    print("Предпросмотр:", [t.name for t in orchard.preview(is_old)])
    count = orchard.batch_update(is_old, set_section)
    print("Обновлено:", count)
    for tree in orchard._trees:
        print(tree.name, tree.section)
