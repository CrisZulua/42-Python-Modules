#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_distillation_0.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 11:25:54 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/05 16:05:12 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from alchemy import potions

if __name__ == "__main__":
    print("=== Distillation 0 ===\n"
          "Direct access to alchemy/potions.py")
    print(f"Testing strength_potion: {potions.strength_potion()}")
    print(f"Testing healing_potion: {potions.healing_potion()}")
