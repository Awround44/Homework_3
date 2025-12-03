
import pytest
from typing import List
from tasks.sorts.insertion_sort.solution import insertion_sort


@pytest.mark.parametrize("input_arr, expected", [
    ([], []),
    ([3], [3]),
    ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
    ([9, 5, 1, 4, 3], [1, 3, 4, 5, 9]),
    ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
    ([2, -1, 2, -1, 0], [-1, -1, 0, 2, 2]),
    ([-1000, -500, 0, 500, 1000], [-1000, -500, 0, 500, 1000]),
    ([1] * 1000, [1] * 1000),  # все элементы одинаковые
    (list(range(1000, 0, -1)), list(range(1, 1001))),  # худший случай: обратный порядок
    ([42], [42]),
])
def test_insertion_sort_correctness(input_arr: List[int], expected: List[int]):
    original = input_arr[:]

    result = insertion_sort(input_arr)

    assert result == expected
    assert input_arr == original, "Исходный массив был изменён! Функция должна возвращать НОВЫЙ список"


def test_insertion_sort_single_and_empty():
    assert insertion_sort([]) == []
    assert insertion_sort([0]) == [0]
    assert insertion_sort([-999]) == [-999]
