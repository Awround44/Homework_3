from tasks.sorts.bubble_sort.solution import bubble_sort_states


def test_already_sorted():
    """Массив уже отсортирован — должен вернуться только один снимок"""
    arr = [1, 2, 3, 4, 5]
    expected = [[1, 2, 3, 4, 5]]
    assert bubble_sort_states(arr) == expected


def test_reverse_sorted():
    """Полностью перевёрнутый массив"""
    arr = [5, 4, 3, 2, 1]
    result = bubble_sort_states(arr)
    assert result == [
        [4, 3, 2, 1, 5],
        [3, 2, 1, 4, 5],
        [2, 1, 3, 4, 5],
        [1, 2, 3, 4, 5]
    ]


def test_with_duplicates_and_negatives():
    """Дубликаты и отрицательные числа"""
    arr = [0, -5, 3, -5, 0, 7, 2]
    result = bubble_sort_states(arr)
    assert result == [
        [-5, 0, -5, 0, 3, 2, 7],
        [-5, -5, 0, 0, 2, 3, 7]
    ]
    assert result[-1] == [-5, -5, 0, 0, 2, 3, 7]


def test_example_from_task():
    """Пример из условия задачи"""
    arr = [3, 7, 9, 4, 3, 1, 8, 5]
    result = bubble_sort_states(arr)
    expected = [
        [3, 7, 4, 3, 1, 8, 5, 9],
        [3, 4, 3, 1, 7, 5, 8, 9],
        [3, 3, 1, 4, 5, 7, 8, 9],
        [3, 1, 3, 4, 5, 7, 8, 9],
        [1, 3, 3, 4, 5, 7, 8, 9]
    ]
    assert result == expected


def test_single_pass_needed():
    """Нужен только один проход с обменами"""
    arr = [1, 3, 2, 4, 5]
    result = bubble_sort_states(arr)
    assert result == [[1, 2, 3, 4, 5]]  # только один обмен → один проход → массив отсортирован


def test_large_random_array():
    """Большой массив — проверка корректности и асимптотики (косвенно)"""
    import random
    random.seed(42)
    arr = [random.randint(-1000, 1000) for _ in range(100)]
    original = arr.copy()

    states = bubble_sort_states(arr)

    # Последнее состояние должно быть отсортированным
    assert states[-1] == sorted(original)

    # Все промежуточные состояния должны быть "частично отсортированными"
    for i, state in enumerate(states):
        # После i-го прохода последние i элементов должны быть на месте
        expected_sorted_tail = sorted(original)[-i - 1:]
        assert state[-(i + 1):] == expected_sorted_tail


def test_empty_and_edge_cases():
    """Граничные случаи — функция должна возвращать один снимок для уже отсортированных массивов"""
    assert bubble_sort_states([]) == [[]]
    assert bubble_sort_states([10]) == [[10]]
    assert bubble_sort_states([2, 1]) == [[1, 2]]
    assert bubble_sort_states([1, 2]) == [[1, 2]]
    assert bubble_sort_states([5]) == [[5]]