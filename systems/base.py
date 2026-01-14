from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from engine import GameEngine


class System:
    def __init__(self, engine: "GameEngine") -> None:
        self.engine = engine
