#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_data.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/13 12:04:27 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/13 12:19:56 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f'{self.name.capitalize()}: {self.height}cm,'
              f' {self.age} days old')


def main() -> None:
    print("=== Garden Plant Registry ===")
    Plant("rose", 25, 30).show()
    Plant("sunflower", 80, 45).show()
    Plant("cactus", 15, 120).show()
    return


if __name__ == "__main__":
    main()
