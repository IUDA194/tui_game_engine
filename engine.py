from dataclasses import dataclass

from inventory import Inventory
from notifications import NotificationSystem
from player import Player
from systems.build import BuildSystem
from systems.drop import DropSystem
from systems.health import HealthSystem
from systems.move import MoveSystem
from systems.persistence import PersistenceSystem
from systems.pickup import PickupSystem
from world import World


@dataclass(frozen=True)
class Ahead:
    x: int
    y: int


class GameEngine:
    def __init__(
        self,
        world: World,
        player: Player,
        inventory: Inventory,
        notifications: NotificationSystem,
        persistence: PersistenceSystem,
    ) -> None:
        self.world = world
        self.player = player
        self.inventory = inventory
        self.notifications = notifications

        # systems (все получают engine)
        self.move_sys = MoveSystem(self)
        self.pickup = PickupSystem(self)
        self.build = BuildSystem(self)
        self.drop = DropSystem(self)
        self.health = HealthSystem(self)
        self.persistence = persistence

    # --- helpers ---

    def dir_delta(self) -> tuple[int, int]:
        d = self.player.direction
        if d == "UP":
            return (0, -1)
        if d == "DOWN":
            return (0, 1)
        if d == "LEFT":
            return (-1, 0)
        return (1, 0)

    def get_ahead(self) -> Ahead | None:
        dx, dy = self.dir_delta()
        x = self.player.pos.x + dx
        y = self.player.pos.y + dy
        if not self.world.in_bounds(x, y):
            return None
        return Ahead(x=x, y=y)

    # --- actions ---

    def action_move(self, direction: str) -> None:
        if direction == "UP":
            self.move_sys.move(0, -1, "UP")
        elif direction == "DOWN":
            self.move_sys.move(0, 1, "DOWN")
        elif direction == "LEFT":
            self.move_sys.move(-1, 0, "LEFT")
        elif direction == "RIGHT":
            self.move_sys.move(1, 0, "RIGHT")

    def action_toggle_wall(self) -> None:
        self.build.toggle_wall_ahead()

    def action_drop_square(self) -> None:
        self.drop.drop_square_ahead()

    def action_save(self) -> None:
        self.persistence.save()

    def action_load(self) -> None:
        self.persistence.load_or_init()

    def action_damage(self, damage: int = 1) -> None:
        self.health.get_damage(damage=damage)
