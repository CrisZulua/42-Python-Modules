#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plot_area.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/12 10:57:40 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/12 10:59:40 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def ft_plot_area():
    length = input("Enter length: ")
    width = input("Enter width: ")
    print(f'Plot area: {int(length) * int(width)}')
