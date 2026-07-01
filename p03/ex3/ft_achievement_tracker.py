#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_achievement_tracker.py                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/25 10:25:44 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/25 10:42:24 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random


achievements: list[str] = [
        'Crafting Genius',
        'World Savior',
        'Master Explorer',
        'Collector Supreme',
        'Untouchable',
        'Boss Slayer',
        'Strategist',
        'Unstoppable',
        'Speed Runner',
        'Survivor',
        'Treasure Hunter',
        'First Steps',
        'Sharp Mind',
        'Hidden Path Finder'
    ]


def gen_player_achievements() -> set[str]:
    total_achieved: int = random.randint(1, len(achievements))
    player_achieved: set[str] = set(
        random.sample(achievements, total_achieved))
    return player_achieved


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    alice: set[str] = gen_player_achievements()
    bob: set[str] = gen_player_achievements()
    charlie: set[str] = gen_player_achievements()
    dylan: set[str] = gen_player_achievements()

    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")

    print("\nAll distinct achievements: "
          f"{alice.union(bob, charlie, dylan)}")

    print("\nCommon achievements: "
          f"{alice.intersection(bob, charlie, dylan)}")

    print("\nOnly Alice has: "
          f"{alice.difference(bob, charlie, dylan)}")
    print("Only Bob has: "
          f"{bob.difference(alice, charlie, dylan)}")
    print("Only Charlie has: "
          f"{charlie.difference(alice, bob, dylan)}")
    print("Only Dylan has: "
          f"{dylan.difference(alice, bob, charlie)}")

    print("\nAlice is missing: "
          f"{set(achievements).difference(alice)}")
    print("Bob is missing: "
          f"{set(achievements).difference(bob)}")
    print("Charlie is missing: "
          f"{set(achievements).difference(charlie)}")
    print("Dylan is missing: "
          f"{set(achievements).difference(dylan)}")
