from systems.base import System
from world import World


class DropSystem(System):
    def drop_square_ahead(self) -> None:
        e = self.engine
        a = e.get_ahead()

        if a is None:
            e.notifications.show("Нельзя выбросить за пределы карты 🚫")
            return

        if e.world.get(a.x, a.y) != World.EMPTY:
            e.notifications.show("Место занято 🚫")
            return

        idx = e.inventory.find_first("square")
        if idx is None:
            e.notifications.show("Нет квадратиков в инвентаре")
            return

        e.inventory.pop(idx)
        e.world.set(a.x, a.y, World.SQUARE)
        e.notifications.show("Вы выбросили предмет □")
