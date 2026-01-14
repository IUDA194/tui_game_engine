from models import Point


class Player:
    def __init__(self, x: int, y: int):
        self.pos = Point(x, y)
        self.direction = "UP"
        self.health_point = 100
