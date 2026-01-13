import sys
from dataclasses import dataclass

from ansi_helpers import ansi_clear
from ansi_helpers import ansi_hide_cursor
from ansi_helpers import ansi_reset
from ansi_helpers import ansi_show_cursor


@dataclass(frozen=True)
class Mark:
    x: int
    y: int
    ch: str = "●"


@dataclass(frozen=True)
class ViewState:
    width: int
    height: int
    marks: tuple[Mark, ...] = ()
    footer: str = "Arrows/WASD move · q/Esc quit"


class Screen:
    def __init__(self, out=None) -> None:
        self._out = out or sys.stdout
        self._cursor_hidden = False

    def __enter__(self) -> "Screen":
        self.hide_cursor()
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        self.show_cursor()

    def hide_cursor(self) -> None:
        if not self._cursor_hidden:
            self._out.write(ansi_hide_cursor())
            self._out.flush()
            self._cursor_hidden = True

    def show_cursor(self) -> None:
        if self._cursor_hidden:
            self._out.write(ansi_show_cursor() + ansi_reset() + "\n")
            self._out.flush()
            self._cursor_hidden = False

    def render(self, state: ViewState) -> None:
        self._out.write(ansi_clear())
        self._out.write("\r\n".join(self._build_frame(state)))
        self._out.flush()

    def _build_frame(self, state: ViewState) -> list[str]:
        w = state.width
        h = state.height

        top = "┌" + "─" * w + "┐"
        bottom = "└" + "─" * w + "┘"

        grid: list[list[str]] = [[" "] * w for _ in range(h)]

        for m in state.marks:
            if 0 <= m.x < w and 0 <= m.y < h:
                grid[m.y][m.x] = (m.ch or " ")[0]

        rows: list[str] = [top]
        for y in range(h):
            rows.append("│" + "".join(grid[y]) + "│")
        rows.append(bottom)
        rows.append(state.footer)
        return rows
