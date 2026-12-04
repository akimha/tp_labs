from game import Archer, Fort, MobileHouse, Attacker, Moveable


def main() -> None:
    robin = Archer("Робин", x=0, y=0)
    enemy = Archer("Вражеский лучник", x=4, y=2)
    fort = Fort("Северная крепость", x=6, y=2, build_turns=2)
    house = MobileHouse("Дом на колёсах", x=1, y=1, build_turns=1)

    for obj in (robin, enemy, fort, house):
        print(obj)

    print("\n-- Ход 1 --")
    robin.attack(enemy)
    print(f"{robin.get_name()} атакует: HP врага = {enemy.get_hp()}")
    fort.build_step()
    house.build_step()
    print(f"Крепость построена: {fort.is_built()}, дом построен: {house.is_built()}")

    print("\n-- Ход 2 --")
    fort.build_step()
    fort.attack(enemy)
    print(f"Крепость стреляет: HP врага = {enemy.get_hp()}, жив: {enemy.is_alive()}")
    house.move(3, 1)
    print(f"Дом переехал в ({house.get_x()}, {house.get_y()})")

    print("\n-- Полиморфизм --")
    for obj in (robin, fort, house):
        roles = [r.__name__ for r in (Attacker, Moveable) if isinstance(obj, r)]
        print(f"{obj.get_name()}: {', '.join(roles)}")


if __name__ == "__main__":
    main()
