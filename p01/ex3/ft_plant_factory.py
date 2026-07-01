#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_factory.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/13 12:57:22 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/18 16:39:38 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float, age_d: int, ty: str) -> None:
        self.name = name
        self.height = height
        self.age_days = age_d
        self.type = ty

    def show(self) -> None:
        print(f'{self.name}: {round(self.height, 2)}cm,'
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
    print("=== Plant Factory Output ===")
    print("Created: ", end="")
    Plant("Rose", 25.0, 30, "Flower").show()
    print("Created: ", end="")
    Plant("Oak", 200.0, 365, "Tree").show()
    print("Created: ", end="")
    Plant("Cactus", 5.0, 90, "Tree").show()
    print("Created: ", end="")
    Plant("Sunflower", 80.0, 45, "Flower").show()
    print("Created: ", end="")
    Plant("Fern", 15.0, 120, "Flower").show()


if __name__ == "__main__":
    main()
