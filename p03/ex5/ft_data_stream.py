#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_stream.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/21 10:41:31 by czuluaga            #+#    #+#            #
#   Updated: 2026/05/21 11:55:07 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import typing
import random


player: list[str] = ["Alice", "Bob", "Dylan", "Charlie"]
action: list[str] = ["move", "grab", "use", "swim", "run", "realease"]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        yield (random.sample(player, 1)[0], random.sample(action, 1)[0])


def consume_event(events:
                  list[tuple[str, str]]) -> typing.Generator[
                      tuple[str, str], None, None]:
    while len(events) > 0:
        event_to_remove: tuple[str, str] = random.sample(events, 1)[0]
        for i in range(len(events)):
            if events[i] == event_to_remove:
                del events[i]
                break
        yield event_to_remove


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    for i in range(1000):
        event: tuple[str, str] = next(gen_event())
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    event_list: list[tuple[str, str]] = [next(gen_event()) for _ in range(10)]
    print(f"Built list of 10 events: {event_list}")

    for i in range(10):
        print(f"Got events from list: {next(consume_event(event_list))}")
        print(f"Remains in list: {event_list}")
