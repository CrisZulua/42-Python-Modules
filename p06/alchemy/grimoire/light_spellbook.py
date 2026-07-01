#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   light_spellbook.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 14:53:58 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/22 11:14:06 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from .light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    return ['earth', 'air', 'fire', 'water', 'wind']


def light_spell_record(spell_name: str, ingredients: str) -> str:
    validation_result: str = validate_ingredients(ingredients)
    if "INVALID" in validation_result:
        return (f"Spell rejected: {spell_name} {validation_result}")
    return (f"Spell recorded: {spell_name} {validation_result}")
