# === Stage 16: История изменений ===
# Project: OrchardLog
class HistoryEntry:
    def __init__(self, field, old_value, new_value, change, timestamp=None):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.change = change
        self.timestamp = timestamp or _now()

    def _fmt(self, value):
        if value is None:
            return "не задано"
        return str(value)

    def __str__(self):
        return (
            f"{self.timestamp}: {self.change} "
            f"'{self.field}' {self._fmt(self.old_value)} -> {self._fmt(self.new_value)}"
        )


def _now():
    import datetime
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


class TreeHistory:
    def __init__(self):
        self.entries = []

    def add(self, entry):
        self.entries.append(entry)

    def log_change(self, field, old_value, new_value, change):
        self.add(HistoryEntry(field, old_value, new_value, change))

    def __str__(self):
        if not self.entries:
            return "(история пуста)"
        return "\n".join(str(e) for e in reversed(self.entries))
