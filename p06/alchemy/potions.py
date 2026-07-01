#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   potions.py                                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 11:15:26 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/28 11:29:02 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from .elements import create_air, create_earth
from elements import create_fire, create_water


def healing_potion() -> str:
    return ("Healing potion brewed with "
            f"'{create_earth()}' and '{create_air()}'")


def strength_potion() -> str:
    return ("Strength potion brewed with "
            f"'{create_fire()}' and '{create_water()}'")
