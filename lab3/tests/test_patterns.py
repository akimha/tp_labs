import unittest

from patterns.abstract_factory import ElfFactory, ElfHouse, ElfWarrior, HumanFactory, HumanWarrior, Village
from patterns.builder import FortBuilder, FortDirector, StoneFortBuilder, WoodenFortBuilder
from patterns.factory_method import Archer, ArcherBarracks, Barracks, Knight, KnightBarracks
from patterns.singleton import GameSettings


class TestSingleton(unittest.TestCase):
    def test_one_instance(self):
        self.assertIs(GameSettings(), GameSettings.get_instance())

    def test_shared_state(self):
        turn = GameSettings().turn
        GameSettings().next_turn()
        self.assertEqual(GameSettings.get_instance().turn, turn + 1)


class TestFactoryMethod(unittest.TestCase):
    def test_creates_units(self):
        self.assertIsInstance(ArcherBarracks().create_unit(), Archer)
        self.assertIsInstance(KnightBarracks().create_unit(), Knight)

    def test_abstract(self):
        with self.assertRaises(TypeError):
            Barracks()


class TestAbstractFactory(unittest.TestCase):
    def test_same_family(self):
        village = Village(ElfFactory())
        self.assertIsInstance(village.warrior, ElfWarrior)
        self.assertIsInstance(village.house, ElfHouse)
        self.assertIsInstance(Village(HumanFactory()).warrior, HumanWarrior)


class TestBuilder(unittest.TestCase):
    def test_forts(self):
        wooden = FortDirector(WoodenFortBuilder()).construct()
        stone = FortDirector(StoneFortBuilder()).construct()
        self.assertEqual((wooden.walls, wooden.cannons), ("деревянные", 1))
        self.assertEqual((stone.walls, stone.cannons), ("каменные", 4))

    def test_abstract(self):
        with self.assertRaises(TypeError):
            FortBuilder()


if __name__ == "__main__":
    unittest.main()
