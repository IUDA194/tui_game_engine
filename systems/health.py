from systems.base import System


class HealthSystem(System):
    def get_damage(self, damage: int) -> None:
        e = self.engine

        e.player.health_point -= damage
        e.notifications.show(f"Ви стратили {damage} ХП")
