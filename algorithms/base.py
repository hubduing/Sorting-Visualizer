from abc import ABC, abstractmethod


class SortingAlgorithm(ABC):
    def __init__(self, name: str = ""):
        self.name = name or self.__class__.__name__

    @abstractmethod
    def sort(self, data: list[int]):
        pass
