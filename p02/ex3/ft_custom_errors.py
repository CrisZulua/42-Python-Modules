#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_custom_errors.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/18 12:57:12 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/11 11:54:41 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error"):
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error"):
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error"):
        super().__init__(message)


def ft_test_plant_error() -> None:
    print("\nTesting PlantError...")
    try:
        raise PlantError("The tomato plant is wilting!")
    except PlantError as e:
        print(f"Caught {e.__class__.__name__}: {e}")


def ft_test_water_error() -> None:
    print("\nTesting WaterError...")
    try:
        raise WaterError("Not enough water in the tank!")
    except WaterError as e:
        print(f"Caught {e.__class__.__name__}: {e}")


def ft_test_garden_error() -> None:
    print("\nTesting catching all garden errors...")

    try:
        raise PlantError("The tomato plant is wilting!")
    except GardenError as e:
        print(f"Caught {e.__class__.__bases__[0].__name__}: {e}")

    try:
        raise WaterError()
    except GardenError as e:
        print(f"Caught {e.__class__.__bases__[0].__name__}: {e}")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    ft_test_plant_error()
    ft_test_water_error()
    ft_test_garden_error()
    print("\nAll custom error types work correctly!")
