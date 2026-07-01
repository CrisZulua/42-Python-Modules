#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_raise_exception.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/15 15:07:03 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/18 10:52:43 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def input_temperature(temp_str: str) -> int:
    temp_num: int = int(temp_str)

    if temp_num < 0:
        raise ValueError(f"{temp_str}°C is too cold for plants (min 0°C)")
    elif temp_num > 40:
        raise ValueError(f"{temp_str}°C is too hot for plants (max 40°C)")
    else:
        return (temp_num)


def test_temperature() -> None:
    temp_str: str = "25"
    print(f"\nInput data is '{temp_str}'")
    num: int = input_temperature(temp_str)
    print(f"Temperature is now {num}°C")

    temp_str = "abc"
    try:
        print(f"\nInput data is '{temp_str}'")
        num = input_temperature(temp_str)
        print(f"Temperature is now {num}°C")
    except ValueError as err:
        print("Caught input_temperature error: ", end="")
        print(err)

    temp_str = "100"
    try:
        print(f"\nInput data is '{temp_str}'")
        num = input_temperature(temp_str)
        print(f"Temperature is now {num}°C")
    except ValueError as err:
        print("Caught input_temperature error: ", end="")
        print(err)

    temp_str = "-50"
    try:
        print(f"\nInput data is '{temp_str}'")
        num = input_temperature(temp_str)
        print(f"Temperature is now {num}°C")
    except ValueError as err:
        print("Caught input_temperature error: ", end="")
        print(err)

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    test_temperature()
