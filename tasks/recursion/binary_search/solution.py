def binary_search(arr: list[int], target: int) -> int:
    """
    Выполняет бинарный поиск элемента target в отсортированном по возрастанию массиве arr.

    Возвращает индекс найденного элемента (любой из равных, если дубликатов несколько)
    или -1, если элемент отсутствует.

    Гарантируется O(log n) по времени и O(1) по дополнительной памяти.
    """
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1