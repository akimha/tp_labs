from __future__ import annotations

from game.game_object import GameObject
from game.interfaces import Attacker, Moveable
from game.units import Unit


class Building(GameObject):
    def __init__(self, name: str, x: int = 0, y: int = 0, build_turns: int = 1):
        if type(self) is Building:
            raise TypeError("Building — абстрактный класс")
        super().__init__(name, x, y)
        self._turns_left = build_turns

    def is_built(self) -> bool:
        return self._turns_left <= 0

    def build_step(self) -> None:
        if self._turns_left > 0:
            self._turns_left -= 1


class Fort(Building, Attacker):
    def __init__(self, name: str, x: int = 0, y: int = 0, build_turns: int = 3,
                 cannon_damage: float = 40.0):
        super().__init__(name, x, y, build_turns)
        self._cannon_damage = cannon_damage

    def attack(self, unit: Unit) -> None:
        if not self.is_built():
            raise RuntimeError(f"{self._name} ещё не достроена")
        unit.receive_damage(self._cannon_damage)


class MobileHouse(Building, Moveable):
    def __init__(self, name: str, x: int = 0, y: int = 0, build_turns: int = 2):
        super().__init__(name, x, y, build_turns)

    def move(self, x: int, y: int) -> None:
        if not self.is_built():
            raise RuntimeError(f"{self._name} ещё не достроен")
        self._x, self._y = x, y
