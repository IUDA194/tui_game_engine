import os
import sys
import time

if os.name == "nt":
    import msvcrt
else:
    import select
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

    def try_read_key(self, timeout: float = 0.0) -> str | None:
        """
        Non-blocking key read. Returns None if no key within timeout seconds.
        Interprets arrow keys like read_key().
        """
        if self._is_windows:
            end = time.monotonic() + max(0.0, timeout)
            # Poll until timeout; use kbhit for non-blocking check
            while True:
                if self._msvcrt.kbhit():
                    ch = self._msvcrt.getwch()
                    if ch in ("\x00", "\xe0"):
                        code = self._msvcrt.getwch()
                        return {
                            "H": "UP",
                            "P": "DOWN",
                            "K": "LEFT",
                            "M": "RIGHT",
                        }.get(code, "UNKNOWN")
                    return ch

                if timeout == 0.0:
                    return None

                now = time.monotonic()
                if now >= end:
                    return None
                # Sleep a tiny amount to avoid busy-spin
                time.sleep(min(0.005, end - now))
        else:
            # Use select to wait for input readiness
            r, _, _ = select.select([sys.stdin], [], [], max(0.0, timeout))
            if not r:
                return None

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
