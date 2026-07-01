#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_water_reminder.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/12 11:18:12 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/12 11:21:12 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_water_reminder():
    last_water = int(input("Days since last watering: "))
    if last_water > 2:
        print("Water the plants!")
        return
    print("Plants are fine")
