import os
import time

from key_reader import KeyReader
from screen import Screen
from screen import ViewState

from .game import DinoGame


def run() -> None:
    # Windows ANSI enable
    if os.name == "nt":
        os.system("")

    game = DinoGame()
    dt = 1.0 / 30.0  # ~30 FPS

    with Screen() as screen, KeyReader() as kr:
        alive = True
        game.reset()
        last = time.monotonic()
        accumulator = 0.0

        while True:
            now = time.monotonic()
            accumulator += now - last
            last = now

            # Input (non-blocking)
            key = kr.try_read_key(0.0)
            if key is not None:
                if not game.on_key(key):
                    return

            # Fixed-step updates to keep physics stable
            while accumulator >= dt:
                accumulator -= dt
                game.tick()
                if game.collides():
                    # Render final state with collision marker
                    state = game.render()
                    screen.render(state)
                    # Game over screen
                    game.high_score = max(game.high_score, game.score)
                    msg = (
                        f"Game Over — Score: {game.score}  High: {game.high_score}. "
                        "Press R to restart or Q/Esc to quit"
                    )
                    # Wait for decision
                    while True:
                        screen.render(
                            ViewState(
                                width=state.width,
                                height=state.height,
                                marks=state.marks,
                                footer=msg,
                            )
                        )
                        k = kr.try_read_key(0.05)
                        if k in ("q", "Q", "ESC", "\x1b"):
                            return
                        if k in ("r", "R"):
                            game.reset()
                            accumulator = 0.0
                            last = time.monotonic()
                            break

            # Render current frame
            screen.render(game.render())

            # Small sleep to avoid busy looping if accumulator < dt
            time.sleep(0.001)


if __name__ == "__main__":
    run()
