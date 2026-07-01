#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_seed_inventory.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/12 11:40:26 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/24 10:57:37 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_seed_inventory(seed_type:  str, quantity: int, unit: str) -> None:
    seed_cap    =  seed_type.capitalize()
    match unit:
        case "packets":
            print(f"{seed_cap} seeds: {quantity} packets available")
        case "grams":
            print(f"{seed_cap} seeds: {quantity} grams total")
        case "area":
            print(f"{seed_cap} seeds: covers {quantity} square meters")
        case _:
            print("Unknown unit type")
