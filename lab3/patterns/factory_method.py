from abc import ABC, abstractmethod


class Unit(ABC):
    @abstractmethod
    def info(self):
        ...


class Archer(Unit):
    def info(self):
        return "Лучник: стреляет издалека"


class Knight(Unit):
    def info(self):
        return "Рыцарь: бьёт мечом вблизи"


class Barracks(ABC):
    @abstractmethod
    def create_unit(self):
        ...

    def train(self):
        unit = self.create_unit()
        return f"Обучен новый боец. {unit.info()}"


class ArcherBarracks(Barracks):
    def create_unit(self):
        return Archer()


class KnightBarracks(Barracks):
    def create_unit(self):
        return Knight()
