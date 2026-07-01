#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   higher_magic.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/03 17:45:32 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/24 15:55:54 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


from collections.abc import Callable


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def attack(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} HP"


def enough_power(target: str, power: int) -> bool:
    if target == 'Dragon' and power > 8:
        return True
    return False


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> tuple[str, str]:
        res1: str = spell1(target, power)
        res2: str = spell2(target, power)
        return (res1, res2)
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amp_spell(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amp_spell


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def caster(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        else:
            return "Spell fizzled"
    return caster


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequencer(target: str, power: int) -> list[str]:
        results: list[str] = []
        for spell in spells:
            results.append(spell(target, power))
        return results
    return sequencer


if __name__ == "__main__":

    try:
        print('\nTesting spell combiner...')
        combiner = spell_combiner(attack, heal)
        res = combiner('Dragon', 8)
        print(f"Combined spell result: {res[0]}, {res[1]}")

        print('\nTesting power amplifier...')
        amp_spell = power_amplifier(attack, 10)
        print(f"Power amplifier result: {amp_spell('Dragon', 8)}")

        print('\nTesting conditional caster...')
        cond_caster = conditional_caster(enough_power, attack)
        print(f"Conditional result: {cond_caster('Dragon', 10)}")

        print('\nTesting spell sequence...')
        sequencer = spell_sequence([attack, heal, amp_spell, heal])
        print(f"Spell sequence result: {sequencer('Wizard', 2)}")
    except Exception as e:
        print(f"\n[ERROR] {e}")
        print("Terminating Execution")
