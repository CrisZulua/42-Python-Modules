#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   alien_contact.py                                     :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/03 10:15:06 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/22 16:11:35 by czuluaga           ###   ########.fr      #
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
import typing
import json
import random


class ContactType(Enum):
    radio = 'radio'
    visual = 'visual'
    physical = 'physical'
    telepathic = 'telepathic'


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(max_length=500)
    is_verified: bool = False

    @model_validator(mode="after")
    def custom_validator(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start with "AC" (Alien Contact)')
        if (self.contact_type.value == ContactType.physical.value):
            if (self.is_verified is False):
                raise ValueError("Physical contact reports must be verified")
        if (self.contact_type.value == ContactType.telepathic.value):
            if (self.witness_count < 3):
                raise ValueError("Telepathic contact requires "
                                 "at least 3 witnesses")
        if (self.signal_strength > 7.0 and self.message_received is None):
            raise ValueError("Signal (>7.0) should include received messages")
        return self


def import_data(file: str) -> list[dict[str, typing.Any]]:
    try:
        with open(file, 'r') as f:
            data: list[dict[str, typing.Any]] = json.load(f)
        return data
    except Exception as e:
        print(e)
        exit(1)


def print_contact(contact: AlienContact) -> None:
    print("Valid contact report:")
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type.name}")
    print(f"Location: {contact.location}")
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    if contact.message_received is not None:
        print(f"Message: '{contact.message_received}'")
    print()


if __name__ == "__main__":
    print("Alien Contact Log Validation")
    print("=============================================")

    # Import all valid generated data
    valid_data = import_data('data_generator/generated_data'
                             '/alien_contacts.json')

    # Get a random sample
    sample = valid_data[random.randint(0, len(valid_data) - 1)]
    # Create valid AlienContact
    try:
        contact: AlienContact = AlienContact(**sample)
        print_contact(contact)
    except ValidationError as e:
        for error in e.errors():
            print(f"{error['msg']}")
        exit(1)
    print("=============================================")

    # Import all invalid generated data
    invalid_data = import_data('data_generator/generated_data'
                               '/invalid_contacts.json')

    # Get a random sample
    sample = invalid_data[random.randint(0, len(invalid_data) - 1)]
    # Create invalid AlienContact
    try:
        contact = AlienContact(**sample)
        print_contact(contact)
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(f"{error['msg']}")
        exit(1)
