#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_coordinate_system.py                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/25 10:09:38 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/25 10:21:27 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        try:
            (x, y, z) = input("Enter new coordinates as floats "
                              "in format 'x,y,z': ").split(",")
        except ValueError:
            print("Invalid syntax")
            continue

        try:
            return (float(x), float(y), float(z))
        except ValueError as e:
            print(f"Error on parameter {e.args[0][35:]}: {e}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")

    print("Get a first set of coordinates")
    (x1, y1, z1) = get_player_pos()
    print(f"Got a first tuple: {(x1, y1, z1)}")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    dis_to_center: float = math.sqrt(x1**2 + y1**2 + z1**2)
    print(f"Distance to center: {round(dis_to_center, 4)}")

    print("\nGet a second set of coordinates")
    (x2, y2, z2) = get_player_pos()
    dis_between: float = math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)
    print("Distance between the 2 sets "
          f"of coordinates: {round(dis_between, 4)}")
