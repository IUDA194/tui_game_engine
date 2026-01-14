import os

from engine import GameEngine
from engine import PersistenceSystem
from inventory import Inventory
from key_reader import KeyReader
from notifications import NotificationSystem
from player import Player
from save_system import SaveSystem
from screen import Screen
from view import ViewBuilder
from world import World

SAVE_PATH = "world.bin"


def bootstrap_world(w: int, h: int) -> World:
    world = World(w, h)

    # стартовые стены
    if h > 6 and w > 6:
        world.set(4, 4, World.WALL)
        world.set(4, 5, World.WALL)

    # стартовые предметы
    if h > 3 and w > 3:
        world.set(2, 2, World.SQUARE)
    if h > 11 and w > 9:
        world.set(8, 10, World.SQUARE)
    if h > 8 and w > 21:
        world.set(20, 7, World.SQUARE)

    return world


def match_actions(e: GameEngine, k: str) -> bool:
    match k:
        # Выход из игры
        case "q" | "Q" | "ESC" | "\x1b":
            e.action_save()
            return False
        # Сохранение (вручную)
        case "p" | "P":
            e.action_save()
        # Действия персонажа
        case "b" | "B":
            e.action_damage()
        case "l" | "L":
            e.action_load()
        case "e" | "E":
            e.action_toggle_wall()
        case "f" | "F":
            e.action_drop_square()
        # Перемещение
        case "UP" | "w" | "W":
            e.action_move("UP")
        case "DOWN" | "s" | "S":
            e.action_move("DOWN")
        case "LEFT" | "a" | "A":
            e.action_move("LEFT")
        case "RIGHT" | "d" | "D":
            e.action_move("RIGHT")
        case _:
            pass

    return True


def main() -> None:
    w, h = 40, 15

    notifications = NotificationSystem()
    inventory = Inventory()
    player = Player(w // 2, h // 2)
    world = bootstrap_world(w, h)

    saver = SaveSystem(SAVE_PATH)

    dummy_engine = None
    persistence = PersistenceSystem(dummy_engine, saver)  # type: ignore

    engine = GameEngine(
        world=world,
        player=player,
        inventory=inventory,
        notifications=notifications,
        persistence=persistence,
    )
    persistence.engine = (
        engine  # подвязываем обратно (чтобы избежать циклов в __init__)
    )

    view = ViewBuilder()

    if os.name == "nt":
        os.system("")

    with Screen() as screen, KeyReader() as kr:
        screen.render(
            view.build(
                engine.world, engine.player, engine.inventory, engine.notifications
            )
        )

        running = True
        while running:
            engine.notifications.tick()

            k = kr.read_key()

            running = match_actions(engine, k)

            screen.render(
                view.build(
                    engine.world, engine.player, engine.inventory, engine.notifications
                )
            )


if __name__ == "__main__":
    main()
