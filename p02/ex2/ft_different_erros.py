#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_different_erros.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/18 10:53:46 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/18 16:15:55 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def garden_operations(operation_number: int) -> float:
    num: float = 0
    match operation_number:
        case 0:
            num = int("abc")
            return (num)
        case 1:
            num = (1 / 0)
            return (num)
        case 2:
            open("non/existent/file")
            return (0)
        case 3:
            text: str = "hola"
            num = text + num
            return (0)
        case _:
            return (1)


def test_error_types() -> None:
    print("Testing operation 0...")
    try:
        garden_operations(0)
        print("Operation completed successfully")
    except (ValueError, ZeroDivisionError,
            FileNotFoundError, TypeError) as e:
        print(f"Caught {e.__class__.__name__}: {e}")

    print("Testing operation 1...")
    try:
        garden_operations(1)
        print("Operation completed successfully")
    except (ValueError, ZeroDivisionError,
            FileNotFoundError, TypeError) as e:
        print(f"Caught {e.__class__.__name__}: {e}")

    print("Testing operation 2...")
    try:
        garden_operations(2)
        print("Operation completed successfully")
    except (ValueError, ZeroDivisionError,
            FileNotFoundError, TypeError) as e:
        print(f"Caught {e.__class__.__name__}: {e}")

    print("Testing operation 3...")
    try:
        garden_operations(3)
        print("Operation completed successfully")
    except (ValueError, ZeroDivisionError,
            FileNotFoundError, TypeError) as e:
        print(f"Caught {e.__class__.__name__}: {e}")

    print("Testing operation 4...")
    try:
        garden_operations(4)
        print("Operation completed successfully")
    except (ValueError, ZeroDivisionError,
            FileNotFoundError, TypeError) as e:
        print(f"Caught {e.__class__.__name__}: {e}")

    print("\nAll error types tested succesfully!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
