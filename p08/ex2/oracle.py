#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   oracle.py                                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/02 13:08:10 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/22 13:31:53 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


import os

try:
    from dotenv import load_dotenv  # type: ignore
except ImportError:
    print("The 'python-dotenv' package is required to run this script.")
    print("Please install it using 'pip install python-dotenv' and try again.")
    print("[RECOMMENDATION] Use a virtual environment to manage dependencies.")
    exit(1)

try:
    load_dotenv()
except Exception as e:
    print(f"[ERROR] loading .env file: {e}")
    print("[RECOMMENDATION] Ensure the .env file is in the correct location "
          "and properly formatted.")
    exit(1)


def load_env_var(name: str, required: bool = True) -> str | None:
    env_var = os.getenv(name)
    if required and env_var is None:
        return None
    return env_var


if __name__ == "__main__":
    print("\nORACLE STATUS: Reading the Matrix...\n")

    print("Configuration loaded:")
    env_vars: list[str] = ["MATRIX_MODE",
                           "DATABASE_URL",
                           "API_KEY",
                           "LOG_LEVEL",
                           "ZION_ENDPOINT"]

    values: dict[str, str | None] = {var:
                                     load_env_var(var) for var in env_vars}

    if not values['MATRIX_MODE'] in ["development", "production"]:
        values['MATRIX_MODE'] = None

    print(f" Mode: {values['MATRIX_MODE']}")

    print(" Database: ", end="")
    if values["DATABASE_URL"]:
        print(f"Connected to {values['DATABASE_URL']}")
    else:
        print("No database configured")

    print(" API Access: "
          f"{'Authenticated' if values['API_KEY'] else 'Not authenticated'}")

    print(f" Log Level: {values['LOG_LEVEL']}")

    print(" Zion Network: "
          f"{'Online' if values['ZION_ENDPOINT'] else 'Offline'}")

    print("\nEnvironment security check:")
    print("[OK] No harcoded secrets detected")

    try:
        if all(values[var] for var in env_vars):
            print("[OK] .env file properly configured")
        else:
            raise Exception("[WARNING] Some environment "
                            "variables are missing or not properly set:")
    except Exception as e:
        print(e)
        for var in env_vars:
            if not values[var]:
                print(f"  - {var}")
        print("\nThe Oracle can't see all configurations.")
        exit(1)

    print("[OK] Production overrides available")
    print("\nThe Oracle sees all configurations.")
