#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_3.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 10:50:18 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/05 15:33:09 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from alchemy import elements

if __name__ == "__main__":
    print("=== Alembic 3 ===\n"
          "Accessing alchemy/elements.py using "
          "'from ... import ...' structure\n"
          f"Testing create_air: {elements.create_air()}")
