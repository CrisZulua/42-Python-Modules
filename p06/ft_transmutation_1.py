#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_transmutation_1.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 14:16:18 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/28 14:19:39 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import alchemy.transmutation


if __name__ == "__main__":
    print("=== Transmutation 1 ===\n"
          "Import transmutation module directly\n"
          "Testing lead to gold: "
          f"{alchemy.transmutation.lead_to_gold()}\n")
