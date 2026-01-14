import os
import pickle

from game_state import GameState


class SaveSystem:
    """
    Отвечает только за сохранение/загрузку GameState в бинарный файл.
    """

    def __init__(self, path: str) -> None:
        self.path = path

    def save(self, state: GameState) -> None:
        with open(self.path, "wb") as f:
            pickle.dump(state, f, protocol=pickle.HIGHEST_PROTOCOL)

    def load(self) -> GameState:
        with open(self.path, "rb") as f:
            return pickle.load(f)

    def exists(self) -> bool:
        return os.path.exists(self.path)
