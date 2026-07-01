#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   construct.py                                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/01 11:17:53 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/22 12:36:07 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
import site


def inside_venv() -> bool:
    return sys.prefix != sys.base_prefix


def in_venv() -> None:
    print("\nMATRIX STATUS: Welcome to the construct\n")

    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {sys.prefix.split('/')[-1]}")
    print(f"Environment Path: {sys.prefix}")

    print("\nSUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting\n"
          "the global system.\n")
    print("Package installation path:\n"
          f"{site.getsitepackages()[0]}\n")


def not_in_venv() -> None:
    print("\nMATRIX STATUS: You're still plugged in\n")

    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected\n")

    print("WARNING: You're in the global environment!")
    print("The machines can see everything you install.\n")

    print("To enter the construct, run:\n"
          "python -m venv matrix_env\n"
          "source matrix_env/bin/activate # On Unix\n"
          "matrix_env\\Scripts\\activate # On Windows\n\n"
          "Then run this program again.")


if __name__ == "__main__":
    if inside_venv():
        in_venv()
    else:
        not_in_venv()
