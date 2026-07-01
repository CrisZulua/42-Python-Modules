#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_1.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 10:36:53 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/28 10:38:59 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from elements import create_water

if __name__ == "__main__":
    print("=== Alembic 1 ===\n"
          "Using: 'from ... import ...' structure to access elements.py")
    print(f"Testing create_water: {create_water()}")
