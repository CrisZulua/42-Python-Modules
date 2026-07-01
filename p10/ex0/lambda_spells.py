#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   lambda_spells.py                                     :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/03 15:52:41 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/24 15:40:27 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts,
                  key=lambda artifact: artifact['power'],
                  reverse=True)


def power_filter(mages: list[dict],
                 min_power: int) -> list[dict]:
    return list(filter(lambda mage: mage['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: '* ' + spell + ' *', spells))


def mage_stats(mages: list[dict]) -> dict:
    max_power = max(mages, key=lambda mage: mage['power'])
    min_power = min(mages, key=lambda mage: mage['power'])
    avg = round(sum([mage['power'] for mage in mages]) / len(mages), 2)
    return {'max_power': max_power, 'min_power': min_power, 'avg_power': avg}


if __name__ == "__main__":

    artifacts = [{'name': 'Earth Shield', 'power': 77, 'type': 'weapon'},
                 {'name': 'Water Chalice', 'power': 64, 'type': 'focus'},
                 {'name': 'Crystal Orb', 'power': 72, 'type': 'relic'},
                 {'name': 'Fire Staff', 'power': 91, 'type': 'accessory'}]

    mages = [{'name': 'Zara', 'power': 71, 'element': 'lightning'},
             {'name': 'Jordan', 'power': 78, 'element': 'wind'},
             {'name': 'River', 'power': 81, 'element': 'fire'},
             {'name': 'Luna', 'power': 51, 'element': 'shadow'},
             {'name': 'River', 'power': 70, 'element': 'water'}]

    spells = ['meteor', 'lightning', 'tsunami', 'heal']

    print("\n⚡ Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts)
    is_first = True
    for artifact in sorted_artifacts:
        print(f"{', ' if not is_first else ''}"
              f"({artifact['name']}: {artifact['power']})", end="")
        is_first = False
    print()

    print("\n⚡ Testing power filter...")
    filter_mages = power_filter(mages, 70)
    is_first = True
    for mage in filter_mages:
        print(f"{', ' if not is_first else ''}"
              f"({mage['name']}: {mage['power']})", end="")
        is_first = False
    print()

    print("\n⚡ Testing spell transformer...")
    transform_spells = spell_transformer(spells)
    is_first = True
    for spell in transform_spells:
        print(f"{', ' if not is_first else ''}"
              f"'{spell}'", end="")
        is_first = False
    print()

    print("\n⚡ Testing mage stats...")
    stats = mage_stats(mages)
    print(f"- Most powerful mage: {stats['max_power']['name']}, "
          f"{stats['max_power']['power']}")
    print(f"- Least powerful mage: {stats['min_power']['name']}, "
          f"{stats['min_power']['power']}")
    print(f"- Average power level: {stats['avg_power']}")
