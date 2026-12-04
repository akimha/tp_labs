import unittest

from game import (Archer, Fort, MobileHouse, GameObject, Unit, Building,
                  Attacker, Moveable)


class TestHierarchy(unittest.TestCase):
    def test_abstract_classes_cannot_be_created(self):
        for cls in (GameObject, Unit, Building, Attacker, Moveable):
            with self.assertRaises(TypeError):
                cls("x")

    def test_unique_ids(self):
        a, b = Archer("a"), Archer("b")
        self.assertNotEqual(a.get_id(), b.get_id())

    def test_interfaces(self):
        archer = Archer("a")
        self.assertIsInstance(archer, Attacker)
        self.assertIsInstance(archer, Moveable)
        self.assertIsInstance(Fort("f"), Attacker)
        self.assertNotIsInstance(Fort("f"), Moveable)
        self.assertIsInstance(MobileHouse("m"), Moveable)
        self.assertNotIsInstance(MobileHouse("m"), Attacker)


class TestUnit(unittest.TestCase):
    def test_damage_and_death(self):
        a = Archer("a", hp=20)
        a.receive_damage(15)
        self.assertEqual(a.get_hp(), 5)
        a.receive_damage(100)
        self.assertEqual(a.get_hp(), 0)
        self.assertFalse(a.is_alive())

    def test_archer_attack_and_range(self):
        a, b = Archer("a", damage=10), Archer("b", x=3, y=3, hp=50)
        a.attack(b)
        self.assertEqual(b.get_hp(), 40)
        with self.assertRaises(ValueError):
            a.attack(Archer("far", x=50))

    def test_archer_move(self):
        a = Archer("a", speed=2)
        a.move(2, 1)
        self.assertEqual((a.get_x(), a.get_y()), (2, 1))
        with self.assertRaises(ValueError):
            a.move(10, 10)


class TestBuildings(unittest.TestCase):
    def test_fort_needs_to_be_built(self):
        f, target = Fort("f", build_turns=2, cannon_damage=30), Archer("t", hp=60)
        self.assertFalse(f.is_built())
        with self.assertRaises(RuntimeError):
            f.attack(target)
        f.build_step()
        f.build_step()
        f.attack(target)
        self.assertEqual(target.get_hp(), 30)

    def test_mobile_house_moves(self):
        m = MobileHouse("m", build_turns=1)
        with self.assertRaises(RuntimeError):
            m.move(1, 1)
        m.build_step()
        m.move(5, 7)
        self.assertEqual((m.get_x(), m.get_y()), (5, 7))


if __name__ == "__main__":
    unittest.main()
