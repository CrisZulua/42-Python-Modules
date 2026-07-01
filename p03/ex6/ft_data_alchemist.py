#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_alchemist.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/21 11:53:36 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/25 11:54:13 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random


players: list[str] = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory',
                      'john', 'kevin', 'Liam']


def main() -> None:
    all_cap_players: list[str] = [player.capitalize() for player in players]

    init_cap_players: list[str] = [player for player in players
                                   if player == player.capitalize()]
    print("=== Game Data Alchemist ===\n")
    print(f"Initial list of players: {players}")
    print(f"New list with all names capitalized: {all_cap_players}")
    print(f"New list of capitalized names only: {init_cap_players}")

    scores: dict[str, int] = {player: random.randint(1, 999)
                              for player in all_cap_players}

    print(f"\nScore dict: {scores}")

    scores_list: list[int] = [scores[score] for score in scores]

    score_average: float = sum(scores_list) / len(scores_list)
    print(f"Score average is {round(score_average, 2)}")

    high_scores: dict[str, int] = {score: scores[score] for score in scores
                                   if scores[score] > score_average}
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
