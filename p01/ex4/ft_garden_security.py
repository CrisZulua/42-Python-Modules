#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_security.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/13 13:23:10 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/18 16:41:14 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float, age_d: int, ty: str) -> None:
        self._name = name
        if (height < 0):
            print(f"{name.capitalize()}: Error, height can't be negative\n"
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
        self._type = ty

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

    def show(self) -> None:
        print(f'{self._name}: {round(self._height, 2)}cm,'
              f' {self._age_days} days old')

    def grow(self) -> None:
        if (self._type == "Flower"):
            self._height += 0.80
        else:
            self._height += 0.10

    def age(self) -> None:
        self._age_days += 1
        self.grow()


def main() -> None:
    print("=== Garden Security System ===")

    plant = Plant("Rose", 15.0, 10, "flower")

    print("Plant created: ", end="")
    plant.show()
    print("")

    plant.set_height(25)
    plant.set_age(30)
    print("")

    plant.set_height(-25)
    plant.set_age(-30)

    print("\nCurrent state: ", end="")
    plant.show()


if __name__ == "__main__":
    main()
