#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_score_analytics.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/25 10:09:29 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/25 10:09:30 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")

    total_args: int = len(sys.argv)
    valid_args: list[int] = []
    if total_args == 1:
        print("No scores provided. "
              "Usage: python3 ft_score_analytics.py <score1> <score2> ...")
    else:
        for arg in sys.argv[1:]:
            try:
                valid_args = valid_args + [int(arg)]
            except ValueError as e:
                print(f"Invalid parameter: {e.args[0][40:]}")
        valid_args_len: int = len(valid_args)
        if valid_args_len == 0:
            print("No scores provided. "
                  "Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        else:
            print(f"Score processed: {valid_args}")
            print(f"Total players: {valid_args_len}")
            print(f"Total score: {sum(valid_args)}")
            print(f"Average score: {sum(valid_args)/valid_args_len:.1f}")
            print(f"High score: {max(valid_args)}")
            print(f"Low score: {min(valid_args)}")
            print(f"Score range: {max(valid_args) - min(valid_args)}")
