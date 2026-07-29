import random


class Array:
    def __init__(self, size: int = 50, min_value: int = 10, max_value: int = 400):
        self.size = size
        self.min_value = min_value
        self.max_value = max_value
        self.data = self._generate()

    def _generate(self) -> list[int]:
        return [random.randint(self.min_value, self.max_value) for _ in range(self.size)]

    def regenerate(self):
        self.data = self._generate()

    def __len__(self) -> int:
        return self.size

    def __getitem__(self, index: int) -> int:
        return self.data[index]

    def __setitem__(self, index: int, value: int):
        self.data[index] = value
