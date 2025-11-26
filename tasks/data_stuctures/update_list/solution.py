from typing import Optional


class Node:
    def __init__(self, value: str, next_item: Optional['Node'] = None):
        self.value = value
        self.next_item = next_item


def solution(node: Node, idx: int) -> Node:
    """Удаляет элемент односвязного списка по заданному индексу (нумерация с 0).

    Возвращает голову обновлённого списка.
    """
    # Если удаляем первый элемент (индекс 0)
    if idx == 0:
        return node.next_item  # новая голова — следующий узел

    # Иначе ищем узел, предшествующий удаляемому
    current = node
    for _ in range(idx - 1):
        current = current.next_item

    # current теперь указывает на узел перед удаляемым
    # Пропускаем удаляемый узел
    if current.next_item is not None:
        current.next_item = current.next_item.next_item

    return node  # голова остаётся прежней (если idx > 0)