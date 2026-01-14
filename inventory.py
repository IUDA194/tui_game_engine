from models import Item


class Inventory:
    def __init__(self) -> None:
        self.items: list[Item] = []

    def add(self, item: Item) -> None:
        self.items.append(item)

    def pop(self, idx: int) -> Item:
        return self.items.pop(idx)

    def count(self, kind: str) -> int:
        return sum(1 for i in self.items if i.kind == kind)

    def find_first(self, kind: str) -> int | None:
        for i, it in enumerate(self.items):
            if it.kind == kind:
                return i
        return None
