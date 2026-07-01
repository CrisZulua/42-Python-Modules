#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_transmutation_0.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 14:11:21 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/28 14:13:13 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import alchemy.transmutation.recipes


if __name__ == "__main__":
    print("=== Transmutation 0 ===\n"
          "Using file alchemy/transmutation/recipes.py directly\n"
          "Testing lead to gold: "
          f"{alchemy.transmutation.recipes.lead_to_gold()}")
