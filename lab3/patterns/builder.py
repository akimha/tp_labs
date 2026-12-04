from abc import ABC, abstractmethod


class Fort:
    def __init__(self):
        self.walls = None
        self.tower = None
        self.cannons = 0

    def __str__(self):
        return f"Крепость: стены {self.walls}, башня {self.tower}, пушек {self.cannons}"


class FortBuilder(ABC):
    def __init__(self):
        self.fort = Fort()

    @abstractmethod
    def build_walls(self):
        ...

    @abstractmethod
    def build_tower(self):
        ...

    @abstractmethod
    def build_cannons(self):
        ...

    def get_result(self):
        return self.fort


class WoodenFortBuilder(FortBuilder):
    def build_walls(self):
        self.fort.walls = "деревянные"

    def build_tower(self):
        self.fort.tower = "низкая"

    def build_cannons(self):
        self.fort.cannons = 1


class StoneFortBuilder(FortBuilder):
    def build_walls(self):
        self.fort.walls = "каменные"

    def build_tower(self):
        self.fort.tower = "высокая"

    def build_cannons(self):
        self.fort.cannons = 4


class FortDirector:
    def __init__(self, builder):
        self.builder = builder

    def construct(self):
        self.builder.build_walls()
        self.builder.build_tower()
        self.builder.build_cannons()
        return self.builder.get_result()
