from collections.abc import Iterable
from dataclasses import dataclass


@dataclass
class Obstacle:
    """A multi-cell obstacle placed relative to (x, y)."""

    x: int
    y: int
    cells: tuple[tuple[int, int], ...]
    ch: str = "█"

    @property
    def width(self) -> int:
        return 1 + max((dx for dx, _ in self.cells), default=0)

    def iter_abs(self) -> Iterable[tuple[int, int]]:
        for dx, dy in self.cells:
            yield self.x + dx, self.y + dy

    def move_left(self, step: int) -> None:
        self.x -= step
