#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   light_validator.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 14:55:49 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/22 11:16:53 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients

    allowed_ings: list[str] = light_spell_allowed_ingredients()
    ing_list: list[str] = [ing.strip() for ing in ingredients.split(",")]

    ing_str: str = ''
    if len(ing_list) > 1:
        first: bool = True
        for ing in ing_list[:-1]:
            if first:
                first = False
                ing_str += ing.capitalize()
            else:
                ing_str += ", " + ing.lower()
        ing_str += f" and {ing_list[-1]}"
    else:
        ing_str += ing_list[0].capitalize()

    for ing in ing_list:
        if ing.lower() in allowed_ings:
            return (f"({ing_str} - VALID)")

    return (f"({ing_str} - INVALID)")
