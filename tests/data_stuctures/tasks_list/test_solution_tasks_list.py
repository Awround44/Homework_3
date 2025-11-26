from tasks.data_stuctures.tasks_list.solution import Node, solution
from unittest.mock import patch
from io import StringIO


def create_list(values: list[str]) -> Node:
    """Вспомогательная функция для создания списка из значений."""
    if not values:
        raise ValueError("Список должен содержать хотя бы один элемент")
    nodes = [Node(val) for val in values]
    for i in range(len(nodes) - 1):
        nodes[i].next_item = nodes[i + 1]
    return nodes[0]


def test_single_node():
    """Тест: список из одного узла"""
    node = Node("hello")
    expected = "hello\n"

    with patch('sys.stdout', new=StringIO()) as fake_out:
        solution(node)
        assert fake_out.getvalue() == expected


def test_multiple_nodes():
    """Тест: список из нескольких узлов"""
    head = create_list(["first", "second", "third", "last"])
    expected = "first\nsecond\nthird\nlast\n"

    with patch('sys.stdout', new=StringIO()) as fake_out:
        solution(head)
        assert fake_out.getvalue() == expected


def test_example_from_task():
    """Тест: пример из условия задачи"""
    node3 = Node("node3")
    node2 = Node("node2", node3)
    node1 = Node("node1", node2)
    node0 = Node("node0", node1)

    expected = "node0\nnode1\nnode2\nnode3\n"

    with patch('sys.stdout', new=StringIO()) as fake_out:
        solution(node0)
        assert fake_out.getvalue() == expected


def test_long_list_performance():
    """Тест: список длиной 5000 элементов (проверка O(n) и отсутствия переполнения стека)"""
    head = create_list([f"item_{i}" for i in range(5000)])

    with patch('sys.stdout', new=StringIO()) as fake_out:
        solution(head)
        output = fake_out.getvalue()
        lines = output.strip().split('\n')
        assert len(lines) == 5000
        assert lines[0] == "item_0"
        assert lines[-1] == "item_4999"


def test_no_stack_overflow_on_max_length():
    """Тест: убедиться, что решение итеративное, а не рекурсивное (важно для n ≤ 5000)"""
    # Если бы решение было рекурсивным — на 5000 элементов был бы RecursionError
    head = create_list(["test"] * 5000)

    try:
        solution(head)
    except RecursionError:
        assert False, "Решение использует рекурсию — будет переполнение стека при n=5000!"


def test_values_with_special_characters():
    """Тест: значения могут содержать любые символы"""
    head = create_list(["hello!", "world 123", "", "   ", "new\nline"])
    expected = "hello!\nworld 123\n\n   \nnew\nline\n"

    with patch('sys.stdout', new=StringIO()) as fake_out:
        solution(head)
        assert fake_out.getvalue() == expected