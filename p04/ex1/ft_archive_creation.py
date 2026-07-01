#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_archive_creation.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/21 14:05:37 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/28 09:44:52 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys
import typing


def get_file_content(args: list[str]) -> str:
    # Test args
    if len(args) != 2:
        raise Exception("Usage: ft_ancient_text.py <file>")

    print("=== Cyber Archives Recovery ===")

    file: str = args[1]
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
    return new_data


if __name__ == "__main__":
    try:
        content: str = get_file_content(sys.argv)

        new_content: str = transform_data(content)
        print("\nTransform data:\n---\n")
        print(new_content)
        print("---")

        file_to_save: str = input("Enter new file name (or empty): ")
        if len(file_to_save) == 0:
            print("Not saving data.")
        else:
            try:
                file_handler: typing.IO[str] = open(file_to_save, "w")
                print(f"Saving data to '{file_to_save}'")
            except Exception as e:
                raise Exception(f"Error opening file '{file_to_save}': {e}"
                                "\nData not saved")

            bytes: int = file_handler.write(new_content)
            file_handler.close()
            if bytes != len(new_content):
                raise Exception(f"Error writing in file '{file_to_save}'")

            print(f"Data saved in file '{file_to_save}'")
    except Exception as e:
        print(e)
