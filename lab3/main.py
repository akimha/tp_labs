from patterns.abstract_factory import ElfFactory, HumanFactory, Village
from patterns.builder import FortDirector, StoneFortBuilder, WoodenFortBuilder
from patterns.factory_method import ArcherBarracks, KnightBarracks
from patterns.singleton import GameSettings


def main():
    print("-- Singleton --")
    first = GameSettings.get_instance()
    second = GameSettings.get_instance()
    first.next_turn()
    print(f"Ход: {second.turn}, один и тот же объект: {first is second}")

    print("\n-- Factory method --")
    for barracks in (ArcherBarracks(), KnightBarracks()):
        print(barracks.train())

    print("\n-- Abstract factory --")
    for factory in (HumanFactory(), ElfFactory()):
        print(Village(factory).show())

    print("\n-- Builder --")
    for builder in (WoodenFortBuilder(), StoneFortBuilder()):
        print(FortDirector(builder).construct())


if __name__ == "__main__":
    main()
