import typing
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    """Validate and ingest different types of data"""
    def __init__(self) -> None:
        self.data: list[str] = []
        self.rank = 0

    @abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self.data:
            raise IndexError("No data left in processor")
        rank = self.rank - len(self.data)
        return rank, self.data.pop(0)


class NumericProcessor(DataProcessor):

    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, (int | float)):
            return True
        elif isinstance(data, list):
            if all(isinstance(i, (int | float)) for i in data):
                return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if isinstance(data, (int | float)):
            self.data.append(str(data))
            self.rank += 1
        elif isinstance(data, list):
            for item in data:
                self.data.append(str(item))
                self.rank += 1


class TextProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(isinstance(i, str) for i in data)
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, str):
            self.data.append(str(data))
            self.rank += 1
        elif isinstance(data, list):
            for item in data:
                self.data.append(item)
                self.rank += 1


class LogProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, dict):
            return bool(data) and all(
                isinstance(key, str) and isinstance(value, str)
                for key, value in data.items()
            )
        if isinstance(data, list):
            return bool(data) and all(
                isinstance(item, dict)
                and bool(item)
                and all(
                    isinstance(key, str) and isinstance(value, str)
                    for key, value in item.items()
                )
                for item in data
            )
        return False

    def ingest(
        self, data: dict[str, str] | list[dict[str, str]]
    ) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, dict):
            self.data.append(": ".join(data.values()))
            self.rank += 1
            return
        for entry in data:
            self.data.append(": ".join(entry.values()))
            self.rank += 1


if __name__ == "__main__":
    np = NumericProcessor()
    tp = TextProcessor()
    lp = LogProcessor()
    lp.ingest(5)
    np.ingest(5)
    print(np.rank)
    np.ingest([1, 2, 3])
    print(np.rank)
    print(np.output())
    tp.ingest("teste")
    tp.ingest(["list", "list1", "list2"])
    print(tp.output())
