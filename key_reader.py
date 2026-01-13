import os
import sys

if os.name == "nt":
    import msvcrt
else:
    import termios
    import tty


class KeyReader:
    """Reads keys without Enter. Works on Windows and Unix"""

    def __enter__(self) -> "KeyReader":
        self._is_windows = os.name == "nt"

        if self._is_windows:
            self._msvcrt = msvcrt
            return self

        self._termios = termios
        self._tty = tty
        self._fd = sys.stdin.fileno()
        self._old = termios.tcgetattr(self._fd)

        tty.setraw(self._fd)
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        if not self._is_windows:
            self._termios.tcsetattr(
                self._fd,
                self._termios.TCSADRAIN,
                self._old,
            )

    def read_key(self) -> str:
        if self._is_windows:
            ch = self._msvcrt.getwch()

            # Windows arrows are 2-byte sequences
            if ch in ("\x00", "\xe0"):
                code = self._msvcrt.getwch()
                return {
                    "H": "UP",
                    "P": "DOWN",
                    "K": "LEFT",
                    "M": "RIGHT",
                }.get(code, "UNKNOWN")

            return ch

        # Unix arrows: ESC [ A/B/C/D
        ch = sys.stdin.read(1)

        if ch == "\x1b":
            nxt = sys.stdin.read(1)
            if nxt == "[":
                code = sys.stdin.read(1)
                return {
                    "A": "UP",
                    "B": "DOWN",
                    "C": "RIGHT",
                    "D": "LEFT",
                }.get(code, "ESC")

            return "ESC"

        return ch
