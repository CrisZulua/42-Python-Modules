#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_age.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/12 11:12:09 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/12 11:15:47 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_plant_age():
    plant_age = int(input("Enter plant age in days: "))
    if plant_age <= 60:
        print("Plant needs more time to grow.")
        return
    print("Plant is ready to harvest!")
