#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   scope_mysteries.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/04 10:53:47 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/24 16:03:04 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from collections.abc import Callable


def mage_counter() -> Callable:
    cnt: int = 0

    def counter() -> int:
        nonlocal cnt
        cnt += 1
        return cnt
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    total_power: int = initial_power

    def accumulator(power: int) -> int:
        nonlocal total_power
        total_power += power
        return total_power
    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:
    def factory(item_name: str) -> str:
        return enchantment_type + " " + item_name
    return factory


def memory_vault() -> dict[str, Callable]:
    memory: dict[str, str] = {}

    def store(key: str, value: str) -> None:
        memory[key] = value

    def recall(key: str) -> str:
        return memory.get(key, "Memory not found")

    return {'store': store, 'recall': recall}


if __name__ == "__main__":
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    for i in range(2):
        print(f"counter_a call {i}: {counter_a()}")
    print(f"counter_b call 0: {counter_b()}")

    print("\nTesting spell accumulator...")
    accumulator = spell_accumulator(100)
    print(f"Base 100, add 20: {accumulator(20)}")
    print(f"Base 100, add 30: {accumulator(30)}")

    print("\nTesting enchantment factory...")
    flame_factory = enchantment_factory('Flaming')
    frozen_factory = enchantment_factory('Frozen')
    print(flame_factory('Sword'))
    print(frozen_factory('Shield'))

    print("\nTesting memoty vault...")
    functions_dict: dict[str, Callable] = memory_vault()
    print("Store 'secret' = 42")
    functions_dict['store']('secret', '42')
    print(f"Recall 'secret' = {functions_dict['recall']('secret')}")
    print(f"Recall 'unknown' = {functions_dict['recall']('unknown')}")
