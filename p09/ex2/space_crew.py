#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   space_crew.py                                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/03 11:49:03 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/22 15:39:58 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

try:
    from pydantic import BaseModel, Field, model_validator, ValidationError
except Exception as e:
    print(f"[{e.__class__.__name__}]: {e}")
    print("[ERROR] Please make sure you install 'pydantic' "
          "in your working environment:")
    print("\tpip install pydantic")
    exit(-1)


from enum import Enum
from datetime import datetime
import json
import typing
import random


class Rank(Enum):
    cadet = 'cadet'
    officer = 'officer'
    liutenant = 'lieutenant'
    captain = 'captain'
    commander = 'commander'


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def mission_validator(self) -> "SpaceMission":
        if not self.mission_id.startswith('M'):
            raise ValueError('Mission ID must start with "M"')
        elif len([member for member in self.crew
                  if member.rank.name in ('commander', 'captain')]) == 0:
            raise ValueError('Must have at least one Commander or Captain')
        elif self.duration_days > 365:
            exp_crew = [m for m in self.crew if m.years_experience > 5]
            if len(exp_crew) < (len(self.crew) / 2):
                raise ValueError('Long missions (> 365 days) '
                                 'need 50% experienced crew (5+ years)')
        for member in self.crew:
            if not member.is_active:
                raise ValueError('All crew members must be active')
        return self


def import_data(file: str) -> list[dict[str, typing.Any]]:
    try:
        with open(file, 'r') as f:
            data: list[dict[str, typing.Any]] = json.load(f)
        return data
    except Exception as e:
        print(e)
        exit(1)


def print_mission(mission: SpaceMission) -> None:
    print("Valid mission created:")
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    for member in mission.crew:
        print(f"- {member.name} ({member.rank.name}) - "
              f"{member.specialization}")
    print()


if __name__ == "__main__":
    print("Space Mission Crew Validation")
    print("============================================")
    # Import all valid generated data
    valid_data = import_data('data_generator/generated_data'
                             '/space_missions.json')

    # Get a random sample
    sample = valid_data[random.randint(0, len(valid_data) - 1)]
    # Create valid SpaceMission
    try:
        mission: SpaceMission = SpaceMission(**sample)
        print_mission(mission)
    except ValidationError as e:
        for error in e.errors():
            print(f"{error['msg']}")
        exit(1)
    print("=============================================")

    # Modify sample to be invalid
    for m in sample['crew']:
        m['is_active'] = False

    # Create invalid SpaceMission
    try:
        mission = SpaceMission(**sample)
        print_mission(mission)
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(f"{error['msg']}")
        exit(1)
