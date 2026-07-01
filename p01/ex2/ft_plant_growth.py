#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_growth.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/13 12:29:02 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/18 16:34:37 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float,
                 age_d: int, type: str) -> None:
        self.name = name
        self.height = height
        self.age_days = age_d
        self.type = type

    def show(self) -> None:
        print(f'{self.name}: {self.height:.1f}cm,'
              f' {self.age_days} days old')

    def grow(self) -> None:
        if (self.type == "Flower"):
            self.height += 0.80
        else:
            self.height += 0.10

    def age(self) -> None:
        self.age_days += 1
        self.grow()


def main() -> None:
    print("=== Garden Plant Growth ===")
    plant = Plant("Rose", 25.0, 30, "Flower")
    init_height = plant.height
    i = 1
    plant.show()
    while (i <= 7):
        print(f"=== Day {i} ===")
        plant.age()
        plant.show()
        i += 1
    print(f"Growth this week: {plant.height - init_height:.1f}cm")


if __name__ == "__main__":
    main()
