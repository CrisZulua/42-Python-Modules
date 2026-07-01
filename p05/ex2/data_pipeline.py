#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   data_pipeline.py                                     :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/22 10:21:11 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/09 10:32:11 by czuluaga           ###   ########.fr      #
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
                self.ingested_data.insert(0, (self.total_processed,
                                              processed_data[pos]))
                self.total_processed += 1
        else:
            self.ingested_data.insert(0, (self.total_processed, str(data)))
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
                self.ingested_data.insert(0, (self.total_processed, data[pos]))
                self.total_processed += 1
        else:
            self.ingested_data.insert(0, (self.total_processed, data))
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
                self.ingested_data.insert(0, (self.total_processed, msg))
                self.total_processed += 1
        else:
            msg = data['log_level'] + ': ' + data['log_message']
            self.ingested_data.insert(0, (self.total_processed, msg))
            self.total_processed += 1


class ExportPlugin(typing.Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class CsvExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        is_first: bool = True
        for item in data:
            if is_first:
                print(f"{item[1]}", end="")
                is_first = False
            else:
                print(f",{item[1]}", end="")
        print()


class JsonExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")
        print("{", end="")
        is_first: bool = True
        for item in data:
            if is_first:
                print(f'"item_{item[0]}": "{item[1]}"', end="")
                is_first = False
            else:
                print(f', "item_{item[0]}": "{item[1]}"', end="")
        print("}")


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        output_data: list[tuple[int, str]] = []
        for proc in self.proc_list:
            output_data = []
            for _ in range(min(nb, len(proc.ingested_data))):
                output_data.append(proc.output())
            plugin.process_output(output_data)


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===")
    print("\nInitialize Data Stream...\n")
    data_stream: DataStream = DataStream()
    data_stream.print_processors_stats()

    print("\nRegistering Processors\n")
    data_stream.register_processor(NumericProcessor())
    data_stream.register_processor(TextProcessor())
    data_stream.register_processor(LogProcessor())

    stream: list[typing.Any] = ['Hello world', [3.14, -1, 2.71],
                                [{'log_level': 'WARNING', 'log_message':
                                  'Telnet access! Use ssh instead'},
                                 {'log_level': 'INFO', 'log_message':
                                  'User wil is connected'}],
                                42,
                                ['Hi', 'five']]

    print(f"Send first batch of data on stream: {stream}")
    data_stream.process_stream(stream)

    print()
    data_stream.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    data_stream.output_pipeline(3, CsvExportPlugin())

    print()
    data_stream.print_processors_stats()

    stream = [21,
              ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
              [{'log_level': 'ERROR', 'log_message':
                '500 server crash'},
               {'log_level': 'NOTICE', 'log_message':
                'Certificate expires in 10 days'}],
              [32, 42, 64, 84, 128, 168],
              'World hello']
    print(f"\nSend another batch of data: {stream}")

    print()
    data_stream.process_stream(stream)
    data_stream.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    data_stream.output_pipeline(5, JsonExportPlugin())

    print()
    data_stream.print_processors_stats()
