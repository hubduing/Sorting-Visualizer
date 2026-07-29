from algorithms.base import SortingAlgorithm


class BubbleSort(SortingAlgorithm):
    def sort(self, data: list[int]):
        steps = []
        arr = data[:]
        n = len(arr)
        for i in range(n):
            sorted_until = n - i
            for j in range(0, n - i - 1):
                swapped = False
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
                steps.append((arr[:], j, j + 1, swapped, sorted_until))
        return steps
