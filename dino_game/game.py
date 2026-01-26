import random

from screen import Mark
from screen import ViewState

from .models import Obstacle
from .world_gen import WorldGen


class DinoGame:
    def __init__(self, w: int = 60, h: int = 18, seed: int | None = None) -> None:
        self.w = w
        self.h = h
        self.ground_y = h - 3
        self.dino_x = 6
        self.dino_yf = float(self.ground_y - 1)
        self.vy = 0.0
        self.gravity = 0.45
        self.jump_impulse = -2.3
        self.double_jump_allowed = False
        self._has_jumped = False

        self.scroll_speed = 0.9  # cells per tick (fractional)
        self.scroll_accum = 0.0

        self.score = 0
        self.high_score = 0

        self.rng = random.Random(seed)
        self.gen = WorldGen(self.w, self.ground_y, self.rng)
        self.obstacles: list[Obstacle] = []

    def reset(self) -> None:
        self.dino_yf = float(self.ground_y - 1)
        self.vy = 0.0
        self.scroll_speed = 0.9
        self.scroll_accum = 0.0
        self.score = 0
        self.obstacles.clear()
        self.gen.dist_since_spawn = 0
        self.gen.next_gap = 14

    def on_key(self, k: str) -> bool:
        # Returns False to quit
        if k in ("q", "Q", "ESC", "\x1b"):
            return False
        if k in (" ", "UP", "w", "W"):
            self.jump()
        return True

    def jump(self) -> None:
        on_ground = int(round(self.dino_yf)) >= self.ground_y - 1
        if on_ground:
            self.vy = self.jump_impulse
            self._has_jumped = True
        elif self.double_jump_allowed and self._has_jumped:
            # Small mid-air correction
            self.vy = self.jump_impulse * 0.8
            self._has_jumped = False

    def tick(self) -> None:
        # Physics
        self.vy += self.gravity
        self.dino_yf += self.vy
        if self.dino_yf >= self.ground_y - 1:
            self.dino_yf = float(self.ground_y - 1)
            self.vy = 0.0
            self._has_jumped = False

        # Scroll
        self.scroll_accum += self.scroll_speed
        moved = 0
        while self.scroll_accum >= 1.0:
            moved += 1
            self.scroll_accum -= 1.0

        if moved:
            for ob in self.obstacles:
                ob.move_left(moved)
            self.gen.on_scrolled(moved)
            # Remove off-screen
            self.obstacles = [
                ob
                for ob in self.obstacles
                if max((x for x, _ in ob.iter_abs()), default=-1) >= 0
            ]

        # Spawn
        self.gen.update_difficulty(self.score)
        self.obstacles.extend(self.gen.try_spawn())

        # Score and speed ramp
        self.score += 1
        if self.score % 250 == 0 and self.scroll_speed < 2.4:
            self.scroll_speed = round(self.scroll_speed + 0.15, 2)

    def collides(self) -> bool:
        dy = int(round(self.dino_yf))
        for ob in self.obstacles:
            for x, y in ob.iter_abs():
                if x == self.dino_x and y == dy:
                    return True
        return False

    def render(self) -> ViewState:
        marks: list[Mark] = []
        # Ground
        for x in range(self.w):
            marks.append(Mark(x=x, y=self.ground_y, ch="─"))

        # Obstacles
        for ob in self.obstacles:
            for x, y in ob.iter_abs():
                if 0 <= x < self.w and 0 <= y < self.h:
                    marks.append(Mark(x=x, y=y, ch=ob.ch))

        # Player
        dino_y = int(round(self.dino_yf))
        marks.append(Mark(x=self.dino_x, y=dino_y, ch="D"))

        footer = (
            f"Space/Up jump · Q/Esc quit   |   Score: {self.score}  "
            f"Speed: {self.scroll_speed:.2f}  Diff: {self.gen.difficulty:.2f}"
        )

        return ViewState(width=self.w, height=self.h, marks=tuple(marks), footer=footer)
