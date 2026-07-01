#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_stream_mangement.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/21 14:05:37 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/08 11:12:47 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
import typing


def get_file_content(args: list[str]) -> str:
    # Test args
    if len(args) != 2:
        print("[STDERR] Usage: ft_ancient_text.py <file>", file=sys.stderr)
        raise Exception

    print("=== Cyber Archives Recovery ===")

    file: str = args[1]
    print(f"Accessing file '{file}'")

    # Open file
    try:
        file_handler: typing.IO[str] = open(file)
    except Exception as e:
        print(f"[STDERR] Error opening file '{file}': {e}", file=sys.stderr)
        raise Exception

    # Read file
    print("---\n")
    content: str = file_handler.read()
    print(content)
    print("---")

    # Close file
    file_handler.close()
    print(f"File '{file}' closed.")
    return content


def transform_data(data: str) -> str:
    new_data: str = ""
    for c in data:
        if (c == '\n'):
            new_data += "#\n"
        else:
            new_data += c
    if new_data[-1:] != '\n':
        new_data += "#"
    print("\nTransform data:\n---\n")
    print(new_data)
    print("---")
    return new_data


def save_data(data: str) -> None:
    print("Enter new file name (or empty): ", end="")
    sys.stdout.flush()
    file_to_save: str = sys.stdin.readline()[:-1]
    if len(file_to_save) == 0:
        print("Not saving data.")
    else:
        try:
            file_handler: typing.IO[str] = open(file_to_save, "w")
            print(f"Saving data to '{file_to_save}'")
        except Exception as e:
            print(f"[STDERR] Error opening file '{file_to_save}': {e}",
                  file=sys.stderr)
            print("Data not saved.")
            raise Exception

        bytes: int = file_handler.write(data)
        file_handler.close()
        if bytes != len(data):
            print(f"[STDERR] Error writing in file '{file_to_save}'",
                  file=sys.stderr)
            raise Exception

        print(f"Data saved in file '{file_to_save}'")


if __name__ == "__main__":
    try:
        content: str = get_file_content(sys.argv)

        new_content: str = transform_data(content)

        save_data(new_content)
    except Exception:
        pass
