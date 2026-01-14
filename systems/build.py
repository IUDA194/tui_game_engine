from systems.base import System
from world import World


class BuildSystem(System):
    def toggle_wall_ahead(self) -> None:
        e = self.engine
        a = e.get_ahead()

        if a is None:
            e.notifications.show("Нельзя строить за пределами карты 🚫")
            return

        if e.world.get(a.x, a.y) == World.SQUARE:
            e.notifications.show("Нельзя строить на предмете 🚫")
            return

        cur = e.world.get(a.x, a.y)
        if cur == World.WALL:
            e.world.set(a.x, a.y, World.EMPTY)
            e.notifications.show("Стена убрана")
            return

        if a.x == e.player.pos.x and a.y == e.player.pos.y:
            return

        e.world.set(a.x, a.y, World.WALL)
        e.notifications.show("Стена поставлена")
