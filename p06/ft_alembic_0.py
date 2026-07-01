#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_0.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 10:25:18 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/28 10:36:19 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import elements

if __name__ == "__main__":
    print("=== Alembic 0 ===\n"
          "Using 'import ...' structure to access elements.py")
    print(f"Testing create_fire: {elements.create_fire()}")
