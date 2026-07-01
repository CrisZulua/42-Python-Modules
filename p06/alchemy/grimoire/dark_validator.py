#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   dark_validator.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 14:55:49 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/28 15:47:32 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:

    allowed_ings: list[str] = dark_spell_allowed_ingredients()
    ing_list: list[str] = ingredients.split(",")

    ing_str: str = ''
    first: bool = True
    for ing in ing_list[:-1]:
        if first:
            first = False
            ing_str += ing.capitalize()
        else:
            ing_str += ", " + ing
    ing_str += f" and {ing_list[-1]}"

    for ing in ing_list:
        if ing.lower() not in allowed_ings:
            return (f"({ing_str} - INVALID)")

    return (f"({ing_str} - VALID)")
