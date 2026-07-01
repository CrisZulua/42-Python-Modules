#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_kaboom_0.py                                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 15:34:14 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/22 11:17:43 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import alchemy.grimoire as ag

if __name__ == "__main__":
    print("=== Kaboom 0 ===\n"
          "Using grimoire module directly\n"
          "Testing record light spell: ", end="")
    print(f"{ag.light_spell_record('Fantasy','earth, wind, fire')}")
