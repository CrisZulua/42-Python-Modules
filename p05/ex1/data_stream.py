#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   data_stream.py                                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/22 10:21:11 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/09 10:13:40 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import typing
import abc


class DataProcessor(abc.ABC):
    def __init__(self) -> None:
        self.ingested_data: list[tuple[int, str]] = []
        self.total_processed: int = 0

    def output(self) -> tuple[int, str]:
        return (self.ingested_data.pop())

    # This method returns a bool that indicates if the provided data
    # can be ingested by this data processor
    @abc.abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abc.abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass


class NumericProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        elif isinstance(data, list):
            return all(isinstance(item, (int, float)) for item in data)
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        store_data_size: int = len(self.ingested_data)

        if self.validate(data) is False:
            raise Exception("Improper numeric data")

        if isinstance(data, list):
            processed_data: list[str] = [str(num) for num in data]
            for i in range(store_data_size,
                           store_data_size + len(processed_data)):
                pos: int = i - store_data_size
                self.ingested_data.insert(0, (i, processed_data[pos]))
                self.total_processed += 1
        else:
            self.ingested_data.insert(0, (store_data_size, str(data)))
            self.total_processed += 1


class TextProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, str):
            return True
        elif isinstance(data, list):
            return all(isinstance(item, str) for item in data)
        return False

    def ingest(self, data: str | list[str]) -> None:
        store_data_size: int = len(self.ingested_data)

        if self.validate(data) is False:
            raise Exception("Invalid data type")

        if isinstance(data, list):
            for i in range(store_data_size, store_data_size + len(data)):
                pos: int = i - store_data_size
                self.ingested_data.insert(0, (i, data[pos]))
                self.total_processed += 1
        else:
            self.ingested_data.insert(0, (store_data_size, data))
            self.total_processed += 1


class LogProcessor(DataProcessor):
    @staticmethod
    def _validate_dict(d: typing.Any) -> bool:
        if 'log_level' not in d or 'log_message' not in d:
            return False
        return (all(isinstance(k, str) and isinstance(v, str)
                    for k, v in d.items()))

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, dict):
            return self._validate_dict(data)
        elif isinstance(data, list):
            return all(isinstance(item, dict) and self._validate_dict(item)
                       for item in data)
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        store_data_size: int = len(self.ingested_data)

        if self.validate(data) is False:
            raise Exception("Invalid data")

        msg: str = ''
        if isinstance(data, list):
            for i in range(store_data_size, store_data_size + len(data)):
                p: int = i - store_data_size
                msg = data[p]['log_level'] + ': ' + data[p]['log_message']
                self.ingested_data.insert(0, (i, msg))
                self.total_processed += 1
        else:
            msg = data['log_level'] + ': ' + data['log_message']
            self.ingested_data.insert(0, (store_data_size, msg))
            self.total_processed += 1


class DataStream():
    def __init__(self) -> None:
        self.proc_list: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.proc_list.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for stream_chunk in stream:
            ingested: bool = False
            for proc in self.proc_list:
                if proc.validate(stream_chunk):
                    proc.ingest(stream_chunk)
                    ingested = True
                    break
            if not ingested:
                print("DataStream error - "
                      f"can't process element in stream: {stream_chunk}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if len(self.proc_list) == 0:
            print("No processor found, no data")
            return
        for proc in self.proc_list:
            processor_name = proc.__class__.__name__
            total = proc.total_processed
            remaining = len(proc.ingested_data)
            print(f"{processor_name}: total {total} items processed, "
                  f"remaining {remaining} on processor")


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===")
    print("\nInitialize Data Stream...")
    data_stream: DataStream = DataStream()
    data_stream.print_processors_stats()

    print("\nRegistering Numeric Processor\n")
    data_stream.register_processor(NumericProcessor())

    stream: list[typing.Any] = ['Hello world', [3.14, -1, 2.71],
                                [{'log_level': 'WARNING', 'log_message':
                                  'Telnet access! Use ssh instead'},
                                 {'log_level': 'INFO', 'log_message':
                                  'User wil isconnected'}],
                                42,
                                ['Hi', 'five']]

    print(f"Send first batch of data on stream: {stream}")
    data_stream.process_stream(stream)

    data_stream.print_processors_stats()

    print("\nRegistering other data processors")
    data_stream.register_processor(TextProcessor())
    data_stream.register_processor(LogProcessor())

    print("Send the same batch again")
    data_stream.process_stream(stream)
    data_stream.print_processors_stats()

    print("\nConsume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    try:
        data_stream.proc_list[0].output()
        data_stream.proc_list[0].output()
        data_stream.proc_list[0].output()
        data_stream.proc_list[1].output()
        data_stream.proc_list[1].output()
        data_stream.proc_list[2].output()
    except Exception:
        print("Couldn't consume data")
    data_stream.print_processors_stats()
