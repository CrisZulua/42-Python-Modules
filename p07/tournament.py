#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   tournament.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/29 13:48:33 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/05 17:23:53 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import ex0
import ex1
import ex2


def battle(opponents: list[tuple[ex0.CreatureFactory,
                                 ex2.BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    try:
        for i in range(len(opponents)):
            for j in range(i + 1, len(opponents)):
                factory1, strategy1 = opponents[i]
                factory2, strategy2 = opponents[j]

                creature1 = factory1.create_base()
                creature2 = factory2.create_base()

                print("\n* Battle *")
                print(creature1.describe())
                print(" vs.")
                print(creature2.describe())
                print(" now  fight!")
                strategy1.act(creature1)
                strategy2.act(creature2)
    except Exception as e:
        print(e)


if __name__ == "__main__":
    flame: ex0.FlameFactory = ex0.FlameFactory()
    aqua: ex0.AquaFactory = ex0.AquaFactory()
    heal: ex1.HealingCreatureFactory = ex1.HealingCreatureFactory()
    transfrom: ex1.TransformCreatureFactory = ex1.TransformCreatureFactory()

    normal_strat: ex2.NormalStrategy = ex2.NormalStrategy()
    aggressive_strat: ex2.AggressiveStrategy = ex2.AggressiveStrategy()
    defensive_strat: ex2.DefensiveStrategy = ex2.DefensiveStrategy()

    print("Tournament 0 (basic)\n"
          " [ (Flameling+Normal), (Healing+Defensive) ]")
    battle([(flame, normal_strat), (heal, defensive_strat)])
    print()

    print("Tournament 1 (error)\n"
          " [ (Flameling+Aggressive), (Healing+Defensive) ]")
    battle([(flame, aggressive_strat), (heal, defensive_strat)])
    print()

    print("Tournament 2 (multiple)\n"
          " [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    battle([(aqua, normal_strat),
            (heal, defensive_strat),
            (transfrom, aggressive_strat)])
