from screen import Mark
from screen import ViewState
from world import World


class ViewBuilder:
    def build(self, world, player, inventory, notifications) -> ViewState:
        marks: list[Mark] = []

        # мир (стены + предметы)
        for y in range(world.h):
            for x in range(world.w):
                ch = world.get(x, y)
                if ch != World.EMPTY:
                    marks.append(Mark(x=x, y=y, ch=ch))

        # игрок (стрелка)
        player_char = {
            "UP": "▲",
            "DOWN": "▼",
            "LEFT": "◀",
            "RIGHT": "▶",
        }[player.direction]
        marks.append(Mark(x=player.pos.x, y=player.pos.y, ch=player_char))

        squares = inventory.count("square")

        help_line = (
            "Move: Arrows/WASD | E wall | F drop | P save | L load | Q quit"
            f"   ||   Inventory: □ x{squares} || HP: {player.health_point}"
        )
        footer = notifications.text or help_line

        return ViewState(
            width=world.w, height=world.h, marks=tuple(marks), footer=footer
        )
