from models import Item
from systems.base import System
from world import World


class PickupSystem(System):
    def try_pickup(self, x: int, y: int) -> None:
        e = self.engine
        if not e.world.in_bounds(x, y):
            return

        if e.world.get(x, y) == World.SQUARE:
            e.inventory.add(Item(kind="square", ch=World.SQUARE))
            e.world.set(x, y, World.EMPTY)
            e.notifications.show("Вы подобрали предмет □")
