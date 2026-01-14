from game_state import GameState
from models import Point
from save_system import SaveSystem
from systems.base import System
from world import World


class PersistenceSystem(System):
    VERSION = 1

    def __init__(self, engine, saver: SaveSystem) -> None:
        super().__init__(engine)
        self.saver = saver

    def save(self) -> None:
        e = self.engine
        state = GameState(
            version=self.VERSION,
            w=e.world.w,
            h=e.world.h,
            player_pos=Point(e.player.pos.x, e.player.pos.y),
            player_dir=e.player.direction,
            grid=e.world.grid,
            inventory=e.inventory.items,
        )
        self.saver.save(state)
        e.notifications.show("Мир сохранён 💾")

    def load_or_init(self) -> None:
        e = self.engine
        if not self.saver.exists():
            e.notifications.show("Сейв не найден")
            return

        state = self.saver.load()
        if getattr(state, "version", None) != self.VERSION:
            e.notifications.show("Несовместимый сейв 🚫")
            return

        e.world = World(state.w, state.h)
        e.world.grid = state.grid

        e.player.pos = state.player_pos
        e.player.direction = state.player_dir

        e.inventory.items = list(state.inventory)

        e.notifications.show("Мир загружен 📂")
