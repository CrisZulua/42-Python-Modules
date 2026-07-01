#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   capacitor.py                                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/29 12:11:07 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/05 18:08:46 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import ex1 as cf2

if __name__ == "__main__":
    print("Testing Creature with healing capability\n base:")
    h_factory: cf2.HealingCreatureFactory = cf2.HealingCreatureFactory()
    heal_creature_base = h_factory.create_base()
    print(heal_creature_base.describe())
    print(heal_creature_base.attack())
    print(heal_creature_base.heal(heal_creature_base.name))
    print(" evolved:")
    heal_creature_evolved = h_factory.create_evolved()
    print(heal_creature_evolved.describe())
    print(heal_creature_evolved.attack())
    print(heal_creature_evolved.heal(heal_creature_evolved.name))
    print()

    print("Testing Creature with transform capability")
    print(" base:")
    t_factory: cf2.TransformCreatureFactory = cf2.TransformCreatureFactory()
    transform_creature_base = t_factory.create_base()
    print(transform_creature_base.describe())
    print(transform_creature_base.attack())
    print(transform_creature_base.transform())
    print(transform_creature_base.attack())
    print(transform_creature_base.revert())
    print(" evolved:")
    transform_creature_evolved = t_factory.create_evolved()
    print(transform_creature_evolved.describe())
    print(transform_creature_evolved.attack())
    print(transform_creature_evolved.transform())
    print(transform_creature_evolved.attack())
    print(transform_creature_evolved.revert())
