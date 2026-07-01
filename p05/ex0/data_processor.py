#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   data_processor.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: czuluaga <czuluaga@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/22 10:21:11 by czuluaga            #+#    #+#            #
#   Updated: 2026/06/09 10:14:55 by czuluaga           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import typing
import abc


class DataProcessor(abc.ABC):
    def __init__(self) -> None:
        self.ingested_data: list[tuple[int, str]] = []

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
        else:
            self.ingested_data.insert(0, (store_data_size, str(data)))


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
        else:
            self.ingested_data.insert(0, (store_data_size, data))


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

        if self.validate(data) is False:
            raise Exception("Invalid data")

        store_data_size: int = len(self.ingested_data)
        msg: str = ''
        if isinstance(data, list):
            for i in range(store_data_size, store_data_size + len(data)):
                p: int = i - store_data_size
                msg = data[p]['log_level'] + ': ' + data[p]['log_message']
                self.ingested_data.insert(0, (i, msg))
        else:
            msg = data['log_level'] + ': ' + data['log_message']
            self.ingested_data.insert(0, (store_data_size, msg))


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")

    print("Testing Numeric Processor...")
    print(f" Trying to validate input '42': {NumericProcessor().validate(42)}")
    print(" Trying to validate input 'Hello': "
          f"{NumericProcessor().validate('Hello')}")

    numproc: NumericProcessor = NumericProcessor()
    try:
        print(" Test invalid ingestion of string 'foo'"
              " without prior validation:")
        numproc.ingest("foo")  # type: ignore
    except Exception as e:
        print(f" Got exception: {e}")

    data: list[int | float] = [1, 2, 3, 4, 5]
    print(f" Processing data: {data}")

    try:
        numproc.ingest(data)
    except Exception as e:
        print(e)
        exit(1)

    print(" Extracting 3 values...")
    extract_item: tuple[int, str] = numproc.output()
    print(f" Numeric value {extract_item[0]}: {extract_item[1]}")
    extract_item = numproc.output()
    print(f" Numeric value {extract_item[0]}: {extract_item[1]}")
    extract_item = numproc.output()
    print(f" Numeric value {extract_item[0]}: {extract_item[1]}")

    print("\nTesting Text Processor...")
    print(f" Trying to validate input '42': {TextProcessor().validate(42)}")

    text_data: list[str] = ['Hello', 'Nexus', 'World']
    print(f" Processing data: {text_data}")
    text_proc: TextProcessor = TextProcessor()

    try:
        text_proc.ingest(text_data)
    except Exception as e:
        print(e)
        exit(1)

    print(" Extracting 1 value...")
    extract_item = text_proc.output()
    print(f" Text value {extract_item[0]}: {extract_item[1]}")

    print("\nTesting Log Processor...")
    log_proc: LogProcessor = LogProcessor()
    print(f" Trying to validate input 'Hello': {log_proc.validate('Hello')}")

    log_data: list[dict[str, str]] = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
    print(f" Processing data: {log_data}")

    try:
        log_proc.ingest(log_data)
    except Exception as e:
        print(e)
        exit(1)

    print(" Extracting 2 values...")
    extract_item = log_proc.output()
    print(f" Log entry {extract_item[0]}: {extract_item[1]}")
    extract_item = log_proc.output()
    print(f" Log entry {extract_item[0]}: {extract_item[1]}")
