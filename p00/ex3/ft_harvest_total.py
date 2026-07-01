#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_harvest_total.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/12 11:01:20 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/12 11:10:55 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_harvest_total():
    harvest_1 = input("Day 1 harvest: ")
    harvest_2 = input("Day 2 harvest: ")
    harvest_3 = input("Day 3 harvest: ")
    print(f'Total harvest: {int(harvest_1) + int(harvest_2) + int(harvest_3)}')
