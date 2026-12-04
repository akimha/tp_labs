from abc import ABC, abstractmethod


class Warrior(ABC):
    @abstractmethod
    def attack(self):
        ...


class House(ABC):
    @abstractmethod
    def describe(self):
        ...


class HumanWarrior(Warrior):
    def attack(self):
        return "Человек атакует мечом"


class HumanHouse(House):
    def describe(self):
        return "Каменный дом людей"


class ElfWarrior(Warrior):
    def attack(self):
        return "Эльф атакует из лука"


class ElfHouse(House):
    def describe(self):
        return "Дом эльфов на дереве"


class RaceFactory(ABC):
    @abstractmethod
    def create_warrior(self):
        ...

    @abstractmethod
    def create_house(self):
        ...


class HumanFactory(RaceFactory):
    def create_warrior(self):
        return HumanWarrior()

    def create_house(self):
        return HumanHouse()


class ElfFactory(RaceFactory):
    def create_warrior(self):
        return ElfWarrior()

    def create_house(self):
        return ElfHouse()


class Village:
    def __init__(self, factory):
        self.warrior = factory.create_warrior()
        self.house = factory.create_house()

    def show(self):
        return f"{self.house.describe()}. {self.warrior.attack()}"
