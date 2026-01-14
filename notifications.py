class NotificationSystem:
    def __init__(self):
        self.text = ""
        self.ttl = 0

    def show(self, msg: str, ttl: int = 4):
        self.text = msg
        self.ttl = ttl

    def tick(self):
        if self.ttl > 0:
            self.ttl -= 1
            if self.ttl == 0:
                self.text = ""
