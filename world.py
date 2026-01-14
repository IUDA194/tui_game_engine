class World:
    WALL = "#"
    EMPTY = " "
    SQUARE = "□"

    def __init__(self, w: int, h: int):
        self.w = w
        self.h = h
        self.grid = [[self.EMPTY] * w for _ in range(h)]

    def in_bounds(self, x, y) -> bool:
        return 0 <= x < self.w and 0 <= y < self.h

    def get(self, x, y) -> str:
        return self.grid[y][x]

    def set(self, x, y, ch: str):
        self.grid[y][x] = ch

    def is_blocked(self, x, y) -> bool:
        return not self.in_bounds(x, y) or self.get(x, y) == self.WALL
