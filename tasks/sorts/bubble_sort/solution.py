from typing import List


def bubble_sort_states(arr: list[int]) -> list[list[int]]:
    """
    Выполняет сортировку пузырьком по возрастанию и возвращает список
    состояний массива после каждого прохода, на котором были произведены обмены.

    Если массив уже отсортирован или обменов не было ни на одном проходе —
    возвращается список с одним элементом — исходным (уже отсортированным) массивом.

    Args:
        arr: список целых чисел для сортировки (может быть изменён в процессе)

    Returns:
        Список снимков массива после каждого результативного прохода
    """
    n = len(arr)
    states = []
    arr = arr.copy()  # не меняем исходный массив вне функции

    # Если уже отсортирован — сразу добавляем и выходим
    if all(arr[i] <= arr[i + 1] for i in range(n - 1)):
        states.append(arr.copy())
        return states

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # После прохода проверяем, были ли обмены
        if swapped:
            states.append(arr.copy())
        # Оптимизация: если не было обменов — массив отсортирован
        if not swapped:
            break

    return states


def main() -> None:
    """
    Читает входные данные и выводит требуемые состояния массива.
    Используется для запуска как самостоятельной программы.
    """
    import sys

    input = sys.stdin.read
    data = input().split()

    n = int(data[0])
    arr = list(map(int, data[1:1 + n]))

    result_states = bubble_sort_states(arr)

    for state in result_states:
        print(' '.join(map(str, state)))


if __name__ == "__main__":
    main()