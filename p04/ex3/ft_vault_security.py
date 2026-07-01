#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_vault_security.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/21 17:06:38 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/21 18:04:59 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def read_from_file(file_name: str) -> tuple[bool, str]:
    try:
        with open(file_name, "r") as f:
            data: str = f.read()
        return (True, data)
    except Exception as e:
        return (False, f"{e}")


def write_to_file(file_name: str, content: str) -> tuple[bool, str]:
    try:
        with open(file_name, "w") as f:
            f.write(content)
        return (True, "Content successfully written to file")
    except Exception as e:
        return (False, f"{e}")


def secure_archive(file_name: str,
                   operation: str = "read",
                   content: str = "") -> tuple[bool, str]:
    match operation:
        case "read":
            return read_from_file(file_name)
        case "write":
            return write_to_file(file_name, content)
        case _:
            return (False, "Uknown Operation")


if __name__ == "__main__":
    print("=== Cyber Archives Security ===\n")

    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file", operation="read"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("master.passwd", operation="read"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    res: tuple[bool, str] = secure_archive("ancient_fragment.txt",
                                           operation="read")
    print(res)

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive("new.txt",
                         operation="write",
                         content=res[1]))
