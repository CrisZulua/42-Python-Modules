#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_5.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 11:02:33 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/28 11:04:01 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from alchemy import create_air

if __name__ == "__main__":
    print("=== Alembic 5 ===\n"
          "Accessing the alchemy module using 'from alchemy import ...'\n"
          f"Testing create_air: {create_air()}")
