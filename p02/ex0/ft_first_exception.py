#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_first_exception.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/15 15:07:03 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/18 09:46:39 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    temp_str: str = "25"
    print(f"Input data is '{temp_str}'")
    num: int = input_temperature(temp_str)
    print(f"Temperature is now {num}°C\n")

    temp_str = "abc"
    try:
        print(f"Input data is '{temp_str}'")
        num = input_temperature(temp_str)
        print(f"Temperature is now {num}°C")
    except ValueError as err:
        print("Caught input_temperature error: ", end="")
        print(err)

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    test_temperature()
