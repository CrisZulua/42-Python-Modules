#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   battle.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/29 10:36:10 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/22 11:56:36 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import ex0 as factory


def test_factories(creature_factory: factory.CreatureFactory) -> None:
    print("Testing factory")
    try:
        print(creature_factory.create_base().describe())
        print(creature_factory.create_base().attack())
    except Exception as e:
        print(e)
        exit(1)

    try:
        print(creature_factory.create_evolved().describe())
        print(creature_factory.create_evolved().attack())
    except Exception as e:
        print(e)
        exit(1)


def base_creatures_fight(creature_factory1: factory.CreatureFactory,
                         creature_factory2: factory.CreatureFactory) -> None:
    print("Testing battle")
    print(creature_factory1.create_base().describe())
    print(" vs.")
    print(creature_factory2.create_base().describe())
    print(" fight!")
    print(creature_factory1.create_base().attack())
    print(creature_factory2.create_base().attack())


if __name__ == "__main__":
    # Instantiate factories
    flame_factory = factory.FlameFactory()
    aqua_factory = factory.AquaFactory()

    # Create base and evolved creatures
    test_factories(flame_factory)
    print()
    test_factories(aqua_factory)
    print()

    # Base creatures fight
    base_creatures_fight(flame_factory, aqua_factory)
