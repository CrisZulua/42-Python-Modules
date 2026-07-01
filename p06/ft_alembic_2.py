#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_2.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 10:39:54 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/28 11:01:37 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import alchemy.elements

if __name__ == "__main__":
    print("=== Alembic 2 ===\n"
          "Accessing alchemy/elements.py using 'import ...' structure\n"
          f"Testing create_earth: {alchemy.elements.create_earth()}")
