from __future__ import annotations

from game.game_object import GameObject
from game.interfaces import Attacker, Moveable


class Unit(GameObject):
    def __init__(self, name: str, x: int = 0, y: int = 0, hp: float = 100.0):
        if type(self) is Unit:
            raise TypeError("Unit — абстрактный класс")
        super().__init__(name, x, y)
        if hp <= 0:
            raise ValueError("hp должно быть положительным")
        self._hp = float(hp)

    def is_alive(self) -> bool:
        return self._hp > 0

    def get_hp(self) -> float:
        return self._hp

    def receive_damage(self, damage: float) -> None:
        if damage < 0:
            raise ValueError("Урон не может быть отрицательным")
        self._hp = max(0.0, self._hp - damage)


class Archer(Unit, Attacker, Moveable):
    def __init__(self, name: str, x: int = 0, y: int = 0, hp: float = 60.0,
                 damage: float = 15.0, attack_range: int = 5, speed: int = 3):
        super().__init__(name, x, y, hp)
        self._damage = damage
        self._attack_range = attack_range
        self._speed = speed

    def _distance_to(self, other: GameObject) -> int:
        return max(abs(self._x - other.get_x()), abs(self._y - other.get_y()))

    def attack(self, unit: Unit) -> None:
        if not self.is_alive():
            raise RuntimeError(f"{self._name} мёртв и не может атаковать")
        if unit is self:
            raise ValueError("Нельзя атаковать самого себя")
        if self._distance_to(unit) > self._attack_range:
            raise ValueError(f"{unit.get_name()} вне радиуса атаки")
        unit.receive_damage(self._damage)

    def move(self, x: int, y: int) -> None:
        if not self.is_alive():
            raise RuntimeError(f"{self._name} мёртв и не может двигаться")
        if max(abs(x - self._x), abs(y - self._y)) > self._speed:
            raise ValueError("Слишком далеко для одного хода")
        self._x, self._y = x, y
