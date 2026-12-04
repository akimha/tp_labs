from abc import ABC
from itertools import count


class GameObject(ABC):
    _id_counter = count(1)

    def __init__(self, name: str, x: int = 0, y: int = 0):
        if type(self) is GameObject:
            raise TypeError("GameObject — абстрактный класс")
        self._id = next(GameObject._id_counter)
        self._name = name
        self._x = x
        self._y = y

    def get_id(self) -> int:
        return self._id

    def get_name(self) -> str:
        return self._name

    def get_x(self) -> int:
        return self._x

    def get_y(self) -> int:
        return self._y

    def __repr__(self) -> str:
        return (f"{type(self).__name__}(id={self._id}, name={self._name!r}, "
                f"x={self._x}, y={self._y})")
