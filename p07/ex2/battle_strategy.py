#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   battle_strategy.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/29 13:03:04 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/29 15:27:28 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import abc
from ex0.creature import Creature


class BattleStrategy(abc.ABC):
    @abc.abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        ...

    @abc.abstractmethod
    def act(self, creature: Creature) -> None:
        ...


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> None:
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return hasattr(creature, "transformed")

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise Exception("Battle error, aborting tournament: "
                            f"Invalid Creature '{creature.name}'"
                            " for this aggressive strategy")
        transform = getattr(creature, "transform")
        revert = getattr(creature, "revert")
        print(transform())
        print(creature.attack())
        print(revert())


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        try:
            heal = getattr(creature, "heal")
            heal(creature.name)
            return True
        except Exception:
            return False

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise Exception("Battle error, aborting tournament: "
                            f"Invalid Creature '{creature.name}'"
                            " for this defensive strategy")
        heal = getattr(creature, "heal")
        print(creature.attack())
        print(heal(creature.name))
