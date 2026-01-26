import random

from .models import Obstacle


class WorldGen:
    """
    Procedural obstacle generator for a 1-lane runner.

    - Controls spawn cadence via gap-in-cells between obstacle groups.
    - Mixes patterns with difficulty-weighted probabilities.
    - Difficulty increases over time, reducing gaps and adding flyers.
    """

    def __init__(self, w: int, ground_y: int, rng: random.Random) -> None:
        self.w = w
        self.ground_y = ground_y
        self.rng = rng
        self.dist_since_spawn = 0  # in scrolled cells
        self.next_gap = 40  # first gap
        self.difficulty = 0.0  # 0..1

    def update_difficulty(self, score: int) -> None:
        # Smooth ramp to 1.0 around ~6000 score
        self.difficulty = min(1.0, score / 6000.0)

    def on_scrolled(self, cells: int) -> None:
        self.dist_since_spawn += max(0, cells)

    def _sample_gap(self) -> int:
        # Base gap shrinks with difficulty; add jitter for variety
        base = int(13 - 7 * self.difficulty)  # 13 -> 6
        jitter = self.rng.randint(0, 5)
        min_gap = 5
        return max(min_gap, base + jitter)

    def _choose_pattern(self) -> tuple[tuple[int, int], ...] | list[tuple[int, int]]:
        # Define base patterns (relative to x,y). Ground-y is handled by caller.
        small = ((0, 0),)
        double = ((0, 0), (1, 0))
        tall = ((0, 0), (0, -1))
        triple_tight = ((0, 0), (1, 0), (2, 0))
        # Group spaced: 3 single blocks with gaps inside group
        group3 = ((0, 0), (2, 0), (5, 0))

        # Weighted choices evolving with difficulty
        d = self.difficulty
        weights: list[tuple[int, tuple[tuple[int, int], ...]]] = [
            (5, small),
            (3, double),
            (2, tall),
            (1 + int(3 * d), triple_tight),
            (int(2 * d), group3),
        ]

        # Normalize and pick
        total = sum(w for w, _ in weights)
        r = self.rng.uniform(0, total)
        acc = 0.0
        for w, p in weights:
            acc += w
            if r <= acc:
                return p
        return small

    def _maybe_bird(self) -> tuple[tuple[int, int], ...] | None:
        # Flyers start appearing after ~35% difficulty
        if self.difficulty < 1:
            return None
        chance = 0.15 + 0.35 * self.difficulty
        if True: #self.rng.random() < chance:
            return ((0, 0),)
        return None

    def try_spawn(self) -> list[Obstacle]:
        """Return new obstacles if enough distance passed; otherwise empty list."""
        spawned: list[Obstacle] = []
        if self.dist_since_spawn < self.next_gap:
            return spawned

        self.dist_since_spawn = 0
        self.next_gap = self._sample_gap()

        # Spawn either ground pattern group or a bird (sometimes both)
        spawn_x = self.w + 4

        # Ground pattern
        pattern = self._choose_pattern()
        spawned.append(
            Obstacle(x=spawn_x, y=self.ground_y - 1, cells=tuple(pattern), ch="█")
        )

        # Optional flyer at random height
        bird = self._maybe_bird()
        if bird is not None:
            # Prefer two heights; ensure it's jumpable
            flyer_h = self.ground_y - self.rng.choice((3, 4, 5))
            spawned.append(Obstacle(x=spawn_x + 3, y=flyer_h, cells=bird, ch="○"))

        return spawned
