from __future__ import annotations


class Node:
    def __init__(self, value: str, next_item: Node | None = None):
        self.value = value
        self.next_item = next_item


def solution(node: Node) -> None:
    """
    Печатает все значения односвязного списка, по одному элементу на строку.

    Args:
        node: Голова (первый узел) односвязного списка.
    """
    current = node
    while current is not None:
        print(current.value)
        current = current.next_item