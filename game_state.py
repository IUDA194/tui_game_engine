from dataclasses import dataclass

from models import Item
from models import Point


@dataclass
class GameState:
    """
    Чистое состояние игры (данные).
    Никакой логики, только то, что нужно сериализовать/восстановить.
    """

    version: int
    w: int
    h: int
    player_pos: Point
    player_dir: str
    grid: list[list[str]]
    inventory: list[Item]
