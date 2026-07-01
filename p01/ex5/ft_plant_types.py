#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_types.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/13 15:41:18 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/13 16:47:52 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float, age_d: int) -> None:
        self._name = name
        if (height < 0):
            print(f"{name.capitalize()}: Error, height can't be negative\n"
                  "Defaulting to 1.0cm")
            self._height = 1.0
        else:
            self._height = height
        if (age_d < 0):
            print(f"{name.capitalize()}: Error, age can't be negative\n"
                  "Defaulting to 1 day old")
            self._age_days = 1
        else:
            self._age_days = age_d

    def set_height(self, height: float) -> None:
        if (height < 0):
            print(f"{self._name.capitalize()}: Error, "
                  "height can't be negative\n"
                  "Height update rejected")
        else:
            print(f"Height updated: {round(height, 2)}cm")
            self._height = height

    def set_age(self, age_days: int) -> None:
        if (age_days < 0):
            print(f"{self._name.capitalize()}: Error, age can't be negative\n"
                  "Age update rejected")
        else:
            print(f"Age updated: {age_days} days")
            self._age_days = age_days

    def get_height(self) -> float:
        return (self._height)

    def get_age(self) -> int:
        return (self._age_days)

    def show(self) -> None:
        print(f'{self._name.capitalize()}: {round(self._height, 2)}cm,'
              f' {self._age_days} days old')

    def grow(self) -> None:
        if (self._age_days > 100):
            self._height += 0.80
        else:
            self._height += 2.1

    def age(self) -> None:
        self._age_days += 1
        self.grow()


class Flower(Plant):
    def __init__(self, name: str, height: float, age_d: int, color: str):
        super().__init__(name, height, age_d)
        self._color = color
        self._blooming = False

    def bloom(self) -> None:
        self._blooming = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if (not self._blooming):
            print(f" {self._name.capitalize()}: has not bloomed yet")
        else:
            print(f" {self._name.capitalize()} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: float, age_d: int, trunk_dm: float):
        super().__init__(name, height, age_d)
        self._trunk_diameter = trunk_dm
        self._shade = False

    def produce_shade(self) -> None:
        self._shade = True
        print(f"The {self._name.capitalize()} now produces a shade of"
              f" {self._height}cm long and {self._trunk_diameter}cm wide")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self._trunk_diameter, 2)}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age_d: int,
                 harvest_season: str, nutritional_value: int):
        super().__init__(name, height, age_d)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self._harvest_season.capitalize()}")
        print(f" Nutritional value: {self._nutritional_value}")

    def age(self) -> None:
        super().age()
        self._nutritional_value += 1


def main() -> None:
    print("=== Garden Plant Types ===")

    print("=== Flower")
    flower = Flower("Rose", 15.0, 10, "red")
    flower.show()

    print("[asking the rose to bloom]")
    flower.bloom()

    flower.show()

    print("\n=== Tree")
    tree = Tree("Oak", 200.0, 365, 5.0)
    tree.show()

    print("[asking the oak to produce shade]")
    tree.produce_shade()

    print("\n=== Vegetable")
    vegetable = Vegetable("Tomato", 5.0, 10, "April", 0)
    vegetable.show()

    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        vegetable.age()
    vegetable.show()


if __name__ == "__main__":
    main()
