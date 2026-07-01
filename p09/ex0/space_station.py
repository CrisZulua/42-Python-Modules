#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   space_station.py                                     :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/02 16:23:01 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/22 15:24:51 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

try:
    from pydantic import BaseModel, Field, ValidationError
except Exception as e:
    print(f"[{e.__class__.__name__}]: {e}")
    print("[ERROR] Please make sure you install 'pydantic' "
          "in your working environment:")
    print("\tpip install pydantic")
    exit(-1)

import random
import datetime
import json
import typing


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime.datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def import_data(file: str) -> list[dict[str, typing.Any]]:
    try:
        with open(file, 'r') as f:
            data: list[dict[str, typing.Any]] = json.load(f)
        return data
    except Exception as e:
        print(e)
        exit(1)


def print_space_station(station: SpaceStation) -> None:
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    print(f"Last maintenance: {station.last_maintenance}")
    print("Status: "
          f"{'Operational' if station.is_operational else 'Non Operational'}")
    if station.notes:
        print(f"Notes: {station.notes}")
    print()


def main() -> None:
    print("Space Station Data Validation")
    print("==========================================================")

    # Import all valid generated data
    data = import_data('data_generator/generated_data/space_stations.json')

    # Get a random sample
    sample = data[random.randint(0, len(data) - 1)]

    try:
        space_station: SpaceStation = SpaceStation(**sample)

        # Print space station info
        print("Valid station created: ")
        print_space_station(space_station)
    except ValidationError as e:
        print("Validation errors")
        for error in e.errors():
            print(f'[{error["loc"][0]}]: {error["msg"]}')

    print("==========================================================")
    # INVALID DATA
    # Import all invalid stations
    invalid_data = import_data("data_generator/generated_data"
                               "/invalid_stations.json")

    # Get invalid sample
    invalid_sample = invalid_data[0]

    # Try to create an invalid instance
    try:
        SpaceStation(**invalid_sample)
    except ValidationError as e:
        print("Expected validation errors")
        for error in e.errors():
            print(f'[{error["loc"][0]}]: {error["msg"]}')


if __name__ == "__main__":
    main()
