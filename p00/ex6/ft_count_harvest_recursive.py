#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_count_harvest_recursive.py                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/12 11:27:26 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/18 09:21:12 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_recursive_print(days: int):
    if days == 1:
        print(f"Day {days}")
        return
    ft_recursive_print(days - 1)
    print(f"Day {days}")


def ft_count_harvest_recursive():
    days = int(input("Days until harvest:  "))
    ft_recursive_print(days)
    print("Harvest Time!")
