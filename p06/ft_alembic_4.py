#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_4.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 10:52:47 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/22 10:51:22 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import alchemy

if __name__ == "__main__":
    print("=== Alembic 4 ===\n"
          "Accessing the alchemy module using 'import alchemy'\n"
          f"Testing create_air: {alchemy.create_air()}")
    print("Now show that not all functions can be reached\n"
          "This will raise an exception!")
    try:
        print("Testing the hidden create_earth: ")
        print(alchemy.create_earth())
    except AttributeError as e:
        print(f"{e.__class__.__name__}: {e}")
