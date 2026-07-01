#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_kaboom_1.py                                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/28 15:51:22 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/05 16:37:05 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


if __name__ == "__main__":
    print("=== Kaboom 1 ===\n"
          "Access to alchemy/grimoire/dark_spellbook.py directly\n"
          "Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    import alchemy.grimoire.dark_spellbook as dsb
    dsb.dark_spell_record("kabooooooooom", "frogs,bats")
