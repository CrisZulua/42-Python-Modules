#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_analytics.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/13 15:41:18 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/18 17:12:51 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float, age_d: int) -> None:
        self._name: str = name
        self._height: float
        self._age_days: int
        if (height < 0):
            print(f"{name}: Error, height can't be negative\n"
                  "Defaulting to 1.0cm")
            self._height = 1.0
        else:
            self._height = height
        if (age_d < 0):
            print(f"{name}: Error, age can't be negative\n"
                  "Defaulting to 1 day old")
            self._age_days = 1
        else:
            self._age_days = age_d
        self.stats = self.Statistics()

    @staticmethod
    def age_older_than_year(age_days: int) -> bool:
        return (age_days > 365)

    @classmethod
    def anonymous(cls):
        return (cls("Unknown plant", 0.0, 0))

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self._name}: Error, "
                  "height can't be negative\n"
                  "Height update rejected")
        else:
            print(f"Height updated: {round(height, 2)}cm")
            self._height = height

    def set_age(self, age_days: int) -> None:
        if (age_days < 0):
            print(f"{self._name}: Error, age can't be negative\n"
                  "Age update rejected")
        else:
            print(f"Age updated: {age_days} days")
            self._age_days = age_days

    def get_height(self) -> float:
        return (self._height)

    def get_age(self) -> int:
        return (self._age_days)

    def get_name(self) -> str:
        return (self._name)

    def show(self) -> None:
        print(f'{self._name}: {round(self._height, 2)}cm,'
              f' {self._age_days} days old')
        self.stats.update_show()

    def grow(self) -> None:
        self._height += 0.80
        self.stats.update_grow()

    def age(self) -> None:
        self._age_days += 1
        self.stats.update_age()

    def display_stats(self) -> None:
        self.stats.display()

    class Statistics:
        def __init__(self):
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0
            self._shade_calls = 0

        def update_grow(self) -> None:
            self._grow_calls += 1

        def update_age(self) -> None:
            self._age_calls += 1

        def update_show(self) -> None:
            self._show_calls += 1

        def update_shade(self) -> None:
            self._shade_calls += 1

        def get_shade_calls(self) -> int:
            return (self._shade_calls)

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, {self._age_calls} age"
                  f", {self._show_calls} show")


class Flower(Plant):
    def __init__(self, name: str, height: float, age_d: int, color: str):
        super().__init__(name, height, age_d)
        self._color = color
        self._blooming = False

    def bloom(self) -> None:
        self._blooming = True

    def age(self) -> None:
        self._age_days += 1
        self.stats.update_age()

    def grow(self) -> None:
        self._height += 8.0
        self.stats.update_grow()

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if (not self._blooming):
            print(f" {self._name}: has not bloomed yet")
        else:
            print(f" {self._name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: float, age_d: int, trunk_dm: float):
        super().__init__(name, height, age_d)
        self._trunk_diameter = trunk_dm
        self._shade = False

    def produce_shade(self) -> None:
        self._shade = True
        self.stats.update_shade()
        print(f"The {self._name} now produces a shade of"
              f" {self._height}cm long and {self._trunk_diameter}cm wide")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self._trunk_diameter, 2)}cm")

    def display_stats(self):
        super().display_stats()
        print(f" {self.stats.get_shade_calls()} shade")


class Seed(Flower):
    def __init__(self, name: str, height: float, age_d: int, color: str):
        super().__init__(name, height, age_d, color)
        self.seeds = 0

    def age(self) -> None:
        self._age_days += 20
        self.stats.update_age()

    def grow(self) -> None:
        self._height += 30.0
        self.stats.update_grow()

    def bloom(self) -> None:
        super().bloom()
        self.seeds = 42

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")


def print_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant.display_stats()


def main() -> None:
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.age_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.age_older_than_year(400)}")

    print("\n=== Flower")
    flower = Flower("Rose", 15.0, 10, "red")
    flower.show()
    print_stats(flower)
    print("[asking the rose to grow and bloom]")
    flower.grow()
    flower.bloom()
    flower.show()
    print_stats(flower)

    print("\n=== Tree")
    tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()
    print_stats(tree)
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    print_stats(tree)

    print("\n=== Seed")
    seed = Seed("Sunflower", 80.0, 45, "yellow")
    seed.show()
    print("[make sunflower grow, age and bloom]")
    seed.age()
    seed.grow()
    seed.bloom()
    seed.show()
    print_stats(seed)

    print("\n=== Anonymous")
    anonymous_plant = Plant.anonymous()
    anonymous_plant.show()
    print_stats(anonymous_plant)


if __name__ == "__main__":
    main()
