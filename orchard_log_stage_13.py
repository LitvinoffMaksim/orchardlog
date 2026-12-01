# === Stage 13: Избранное ===
# Project: OrchardLog
import json
from datetime import date


class Favorite:
    def __init__(self, tree_id, tree_name):
        self.tree_id = tree_id
        self.tree_name = tree_name

    def to_dict(self):
        return {"tree_id": self.tree_id, "tree_name": self.tree_name}

    @staticmethod
    def from_dict(data):
        return Favorite(data["tree_id"], data["tree_name"])


class FavoriteBook:
    def __init__(self, path="favorites.json"):
        self.path = path
        self.favorites = []

    def _load(self):
        if self.path.exists():
            with open(self.path, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.favorites = [Favorite.from_dict(item) for item in data]

    def _save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump([item.to_dict() for item in self.favorites], f, ensure_ascii=False, indent=2)

    def is_favorite(self, tree):
        for item in self.favorites:
            if item.tree_id == tree.tree_id:
                return True
        return False

    def add_favorite(self, tree):
        if not self.is_favorite(tree):
            self.favorites.append(Favorite(tree.tree_id, tree.tree_name))
            self._save()

    def remove_favorite(self, tree):
        if self.is_favorite(tree):
            self.favorites = [item for item in self.favorites if item.tree_id != tree.tree_id]
            self._save()

    def get_favorites(self):
        return [item.tree_name for item in self.favorites]
