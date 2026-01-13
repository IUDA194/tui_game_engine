import os
from dataclasses import dataclass

from key_reader import KeyReader
from screen import Mark
from screen import Screen
from screen import ViewState


@dataclass
class Point:
    x: int
    y: int


class App:
    def __init__(self, width: int = 30, height: int = 12) -> None:
        self.w = width
        self.h = height
        self.p = Point(x=width // 2, y=height // 2)
        self.running = True

    def clamp(self) -> None:
        self.p.x = max(0, min(self.w - 1, self.p.x))
        self.p.y = max(0, min(self.h - 1, self.p.y))

    def handle_key(self, k: str) -> None:
        if k in ("q", "Q", "ESC", "\x1b"):
            self.running = False
            return

        if k in ("UP", "w", "W"):
            self.p.y -= 1
        elif k in ("DOWN", "s", "S"):
            self.p.y += 1
        elif k in ("LEFT", "a", "A"):
            self.p.x -= 1
        elif k in ("RIGHT", "d", "D"):
            self.p.x += 1

        self.clamp()

    def view_state(self) -> ViewState:
        return ViewState(
            width=self.w,
            height=self.h,
            marks=(
                Mark(x=self.p.x, y=self.p.y, ch="●"),
                Mark(x=4, y=4, ch="#"),
                Mark(x=4, y=5, ch="#"),

            ),
            footer="Arrows/WASD move · q/Esc quit",
        )

    def run(self) -> None:
        if os.name == "nt":
            os.system("")

        with Screen() as screen, KeyReader() as kr:
            screen.render(self.view_state())

            while self.running:
                k = kr.read_key()
                self.handle_key(k)
                screen.render(self.view_state())


if __name__ == "__main__":
    App(width=40, height=15).run()
