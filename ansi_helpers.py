def ansi_clear() -> str:
    return "\x1b[2J\x1b[H"  # clear screen + home


def ansi_move(row: int, col: int) -> str:
    # 1-based positions
    return f"\x1b[{row};{col}H"


def ansi_hide_cursor() -> str:
    return "\x1b[?25l"


def ansi_show_cursor() -> str:
    return "\x1b[?25h"


def ansi_reset() -> str:
    return "\x1b[0m"
