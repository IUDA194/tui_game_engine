from systems.base import System


class MoveSystem(System):
    def move(self, dx: int, dy: int, direction: str) -> None:
        e = self.engine
        e.player.direction = direction

        nx = e.player.pos.x + dx
        ny = e.player.pos.y + dy

        if e.world.is_blocked(nx, ny):
            e.notifications.show("Туда нельзя 🚫")
            return

        e.player.pos.x = nx
        e.player.pos.y = ny

        e.pickup.try_pickup(nx, ny)
