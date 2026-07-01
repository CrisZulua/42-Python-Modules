#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_command_quest.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/25 10:09:24 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/25 10:09:25 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")
    total_args: int = len(sys.argv)
    if (total_args == 1):
        print("No arguments provided!")
    else:
        print(f"Arguments received: {total_args - 1}")
        i: int = 1
        while i < total_args:
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
    print(f"Total arguments: {total_args}")
