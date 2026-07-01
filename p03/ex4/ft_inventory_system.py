#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_inventory_system.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/25 11:42:20 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/25 11:42:21 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


def parse_arguments(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args[1:]:
        try:
            try:
                (item, quantity) = arg.split(":")
            except ValueError:
                raise ValueError(f"Error - Invalid parameter: '{arg}'")

            if item in inventory:
                raise ValueError(f"Redundant item '{item}' - discarding")

            try:
                quantity_int: int = int(quantity)
                inventory[item] = quantity_int
            except ValueError as e:
                raise ValueError(f"Quantity error for '{item}': {e}")
        except Exception as e:
            print(e)
    return inventory


def get_most_item(inventory: dict[str, int]) -> tuple[str, int]:
    most_item: tuple[str, int] = (list(inventory.keys())[0],
                                  inventory[list(inventory.keys())[0]])
    for item in inventory:
        if inventory[item] > most_item[1]:
            most_item = (item, inventory[item])
    return most_item


def get_least_item(inventory: dict[str, int]) -> tuple[str, int]:
    least_item: tuple[str, int] = (list(inventory.keys())[0],
                                   inventory[list(inventory.keys())[0]])
    for item in inventory:
        if inventory[item] < least_item[1]:
            least_item = (item, inventory[item])
    return least_item


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    total_args: int = len(sys.argv)
    if total_args == 1:
        print("No items provided. Usage: python3 "
              "ft_inventory_system.py <item_name>:<quantity> ...")
    else:
        try:
            inventory: dict[str, int] = parse_arguments(sys.argv)
            if len(inventory) == 0:
                raise Exception("Inventory Empty!")
            print(f"Got inventory: {inventory}")
            print(f"Item list: {list(inventory.keys())}")
            print(f"Total quantity of the {len(inventory)} items: "
                  f"{sum(inventory.values())}")

            for item in inventory:
                total: int = 100 * inventory[item]
                print(f"Item {item} represents "
                      f"{ total / sum(inventory.values()):.1f}%")

            most_item: tuple[str, int] = get_most_item(inventory)
            print(f"Item most abundant: {most_item[0]}"
                  f" with quantity {most_item[1]}")

            least_item: tuple[str, int] = get_least_item(inventory)
            print(f"Item least abundant: {least_item[0]}"
                  f" with quantity {least_item[1]}")

            inventory.update({"magic_item": 1})
            print(f"Updated inventory: {inventory}")
        except Exception as e:
            print(e)
