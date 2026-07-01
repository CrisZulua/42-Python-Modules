#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_ancient_text.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/21 14:05:37 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/21 14:28:11 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
import typing

if __name__ == "__main__":
    try:
        # Test args
        if len(sys.argv) != 2:
            raise Exception("Usage: ft_ancient_text.py <file>")

        print("=== Cyber Archives Recovery ===")

        file: str = sys.argv[1]
        print(f"Accessing file '{file}'")

        # Open file
        try:
            file_handler: typing.IO[str] = open(file)
        except Exception as e:
            raise Exception(f"Error opening file '{file}': {e}")

        # Read file
        print("---\n")
        content: str = file_handler.read()
        print(content)
        print("---")

        # Close file
        file_handler.close()
        print(f"File '{file}' closed.")
    except Exception as e:
        print(e)
