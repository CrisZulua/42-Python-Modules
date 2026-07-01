#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   functools_artifacts.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/04 12:40:25 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/24 16:04:37 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from collections.abc import Callable
from functools import reduce, partial, lru_cache, singledispatch
import operator
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    try:
        res: int = 0
        match operation:
            case 'add':
                res = reduce(operator.add, spells)
            case 'multiply':
                res = reduce(operator.mul, spells)
            case 'max':
                res = reduce(lambda x, y: x if x > y else y, spells)
            case 'min':
                res = reduce(lambda x, y: x if x < y else y, spells)
            case _:
                raise ValueError("Unknown operation")
        return res
    except Exception as e:
        print(e)
        exit(1)


def base_enchantment(power: int, element: str, target: str) -> str:
    return f"{target} has been enchanted with {element} for {power} power"


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    fire = partial(base_enchantment, 50, 'Fire')
    frozen = partial(base_enchantment, 50, 'Frozen')
    flying = partial(base_enchantment, 50, 'Flying')
    return {'fire': fire, 'frozen': frozen, 'flying': flying}


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @singledispatch
    def dispatcher(spell: Any) -> str:
        return "Unknown spell type"

    @dispatcher.register(int)
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @dispatcher.register(str)
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @dispatcher.register(list)
    def _(spell: list[Any]) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return dispatcher


if __name__ == "__main__":
    print("\nTesting spell reducer...")
    spells: list[int] = [1, 2, 3, 4, 5]
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")

    print("\nTesting partial_enchanment...")
    enchantments: dict[str,
                       Callable[[str],
                                str]] = partial_enchanter(base_enchantment)
    print(enchantments['fire']('Wizard'))
    print(enchantments['frozen']('Dragon'))
    print(enchantments['flying']('Knight'))

    print("\nTesting memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")
    print(memoized_fibonacci.cache_info())

    print("\nTesting spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(dispatcher(42))
    print(dispatcher('fireball'))
    print(dispatcher([1, 2, 3]))
    print(dispatcher(2.0))
