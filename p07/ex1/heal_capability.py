#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   heal_capability.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/29 11:25:16 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/29 15:35:20 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import abc
from ex0.creature import Creature
from ex0.creature_factory import CreatureFactory


class HealCapability(abc.ABC):
    @abc.abstractmethod
    def heal(self, target: str) -> str:
        ...


class Sproutling(Creature, HealCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Sproutling", "Grass")
        HealCapability.__init__(self)

    def attack(self) -> str:
        return "Sproutling uses Vine Whip!"

    def heal(self, target: str) -> str:
        return f"{target} heals itself for a small amount"


class Bloomelle(Creature, HealCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Bloomelle", "Grass/Fairy")
        HealCapability.__init__(self)

    def attack(self) -> str:
        return "Bloomelle uses Petal Dance!"

    def heal(self, target: str) -> str:
        return f"{target} heals itself and others for a large amount"


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Sproutling:
        return Sproutling()

    def create_evolved(self) -> Bloomelle:
        return Bloomelle()
