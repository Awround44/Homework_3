from tasks.data_stuctures.update_list.solution import Node, solution


def _make_list(values):
    """Вспомогательная функция: создаёт список из значений [v0, v1, ..., vn]"""
    if not values:
        return None
    head = Node(values[0])
    current = head
    for v in values[1:]:
        current.next_item = Node(v)
        current = current.next_item
    return head


def _to_list(head):
    """Преобразует список в обычный Python list для удобного сравнения"""
    result = []
    while head is not None:
        result.append(head.value)
        head = head.next_item
    return result


def test_delete_first_element():
    # Список: 1 -> 2 -> 3 -> 4
    head = _make_list(["1", "2", "3", "4"])
    new_head = solution(head, 0)
    assert _to_list(new_head) == ["2", "3", "4"]
    assert new_head.value == "2"


def test_delete_middle_element():
    # Список: a -> b -> c -> d -> e
    head = _make_list(["a", "b", "c", "d", "e"])
    new_head = solution(head, 2)  # удаляем "c"
    assert _to_list(new_head) == ["a", "b", "d", "e"]
    assert new_head.value == "a"
    assert new_head.next_item.next_item.value == "d"


def test_delete_last_element():
    # Список: x -> y -> z
    head = _make_list(["x", "y", "z"])
    new_head = solution(head, 2)  # удаляем "z"
    assert _to_list(new_head) == ["x", "y"]
    assert new_head.next_item.next_item is None


def test_delete_from_two_element_list():
    # Список: first -> second
    head = _make_list(["first", "second"])
    new_head = solution(head, 1)
    assert _to_list(new_head) == ["first"]
    assert new_head.next_item is None


def test_delete_from_single_element_list():
    # Список: only
    head = Node("only")
    new_head = solution(head, 0)
    assert new_head is None  # после удаления единственного элемента список пуст


def test_example_from_task():
    node3 = Node("node3")
    node2 = Node("node2", node3)
    node1 = Node("node1", node2)
    node0 = Node("node0", node1)

    new_head = solution(node0, 1)  # удаляем node1

    assert new_head is node0
    assert new_head.value == "node0"
    assert new_head.next_item is node2
    assert new_head.next_item.value == "node2"
    assert new_head.next_item.next_item is node3
    assert new_head.next_item.next_item.next_item is None