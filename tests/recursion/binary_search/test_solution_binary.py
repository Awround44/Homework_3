from tasks.recursion.binary_search.solution import binary_search


def test_empty_array():    assert binary_search([], 42) == -1


def test_single_element_found():
    assert binary_search([5], 5) == 0


def test_single_element_not_found():
    assert binary_search([10], 0) == -1


def test_target_at_start():
    arr = [1, 2, 3, 4, 5]
    assert binary_search(arr, 1) == 0


def test_target_at_end():
    arr = [1, 2, 3, 4, 5]
    assert binary_search(arr, 5) == 4


def test_target_in_middle():
    arr = [10, 20, 30, 40, 50, 60]
    assert binary_search(arr, 40) == 3


def test_target_not_present():
    arr = [1, 3, 5, 7, 9]
    assert binary_search(arr, 4) == -1


def test_duplicates_returns_any_valid_index():
    """Проверяем, что возвращается любой корректный индекс при наличии дубликатов"""
    arr = [1, 2, 2, 2, 2, 3, 4]
    idx = binary_search(arr, 2)
    assert idx in (1, 2, 3, 4)  # любой из индексов с двойкой — валидно


def test_large_values_within_limits():
    arr = [-10**9, -500000000, 0, 500000000, 10**9]
    assert binary_search(arr, -10**9) == 0
    assert binary_search(arr, 10**9) == 4
    assert binary_search(arr, 123) == -1


def test_algorithmic_complexity_implicit():
    """
    Косвенная проверка логарифмической сложности:
    для массива длиной 10^6 поиск должен выполняться за < 20 итераций.
    Здесь просто убеждаемся, что функция работает на максимальном размере.
    """
    arr = list(range(10**6))
    assert binary_search(arr, 0) == 0
    assert binary_search(arr, 999999) == 999999
    assert binary_search(arr, 500000) == 500000
    assert binary_search(arr, -1) == -1
    assert binary_search(arr, 10**6) == -1