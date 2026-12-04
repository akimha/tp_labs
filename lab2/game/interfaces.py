from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from game.units import Unit


class Attacker(ABC):
    @abstractmethod
    def attack(self, unit: Unit) -> None:
        ...


class Moveable(ABC):
    @abstractmethod
    def move(self, x: int, y: int) -> None:
        ...
