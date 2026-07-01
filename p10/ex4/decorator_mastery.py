#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   decorator_mastery.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/04 16:39:34 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/24 16:12:08 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from functools import wraps
from collections.abc import Callable
import time
from typing import Any


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper() -> Any:
        print(f"Casting {func.__name__}...")
        start = time.time()
        result = func()
        stop = time.time()
        print(f"Spell completed in {stop - start:.4f} seconds")
        return result
    return wrapper


# Three layers:
# 1 - power_validator: the factory, its job is to accept configuration
#     arguments.
# 2 - decorator: Accepts the original function you wnat to modify
# 3 - wrapper: Replaces the original function and handle the actual logic
#     checks the power. This is the actual code that runs
def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> str:
            # Extract power from either positional or keyword arguments
            if 'power' in kwargs:
                power = kwargs['power']
            elif len(args) > 1:  # For methods: (self, power, ...)
                power = args[1]
            elif len(args) > 0:  # For functions: (power, ...)
                power = args[0]
            else:
                return "Power argument not provided"
            if power >= min_power:
                return func(*args, **kwargs)
            else:
                return "Insufficient power for this spell"
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper() -> str:
            for i in range(max_attempts):
                try:
                    res: str = func()
                    return res
                except Exception:
                    if i + 1 < max_attempts:
                        print("Spell failed, retrying... "
                              f"(attempt {i + 1}/{max_attempts})")
                    else:
                        break
                    continue
            return f"Spell casting failed after {max_attempts} attemps"
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        if len(name) < 3:
            return False
        for c in name:
            if not (c.isalpha() or c == ' '):
                return False
        return True

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


@spell_timer
def fireball() -> str:
    for _ in range(5000):
        pass
    return "Fireball cast!"


@power_validator(10)
def attack(power: int) -> str:
    return "Attack enemies!"


@retry_spell(3)
def exception_spell() -> Exception:
    raise Exception


@retry_spell(3)
def wagh_spell() -> str:
    return "Waaaaaaagh spelled !"


if __name__ == "__main__":
    print("\nTesting spell timer...")
    print(f"Result: {fireball()}")

    print("\nTesting power validator...")
    print(attack(power=1))
    print(attack(power=20))

    print("\nTesting retrying spell...")
    print(exception_spell())
    print(wagh_spell())

    print("\nTesting MageGuild...")
    mage: MageGuild = MageGuild()
    print(MageGuild.validate_mage_name('Merlin'))
    print(MageGuild.validate_mage_name('Merlin - The Mage'))

    print(mage.cast_spell(spell_name='Lightning', power=15))
    print(mage.cast_spell(spell_name='Lightning', power=8))
