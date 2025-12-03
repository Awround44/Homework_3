from tasks.data_stuctures.bracket_sequence.solution import is_correct_bracket_seq


def test_empty_string_is_valid():
    """Пустая строка — корректная последовательность"""
    assert is_correct_bracket_seq("") is True


def test_simple_valid_pairs():
    """Простые пары всех типов"""
    assert is_correct_bracket_seq("()") is True
    assert is_correct_bracket_seq("[]") is True
    assert is_correct_bracket_seq("{}") is True


def test_nested_correct_sequences():
    """Вложенные корректные последовательности"""
    assert is_correct_bracket_seq("{[()]}") is True
    assert is_correct_bracket_seq("({[]})") is True
    assert is_correct_bracket_seq("[[{}()]]") is True
    assert is_correct_bracket_seq("({}[{}])") is True


def test_invalid_closing_first():
    """Закрывающая скобка идёт раньше открывающей"""
    assert is_correct_bracket_seq(")") is False
    assert is_correct_bracket_seq("]{}") is False
    assert is_correct_bracket_seq("{[}]") is False


def test_unmatched_opening_brackets():
    """Остались незакрытые открывающие скобки"""
    assert is_correct_bracket_seq("(") is False
    assert is_correct_bracket_seq("{[()") is False
    assert is_correct_bracket_seq("(([]){") is False


def test_wrong_bracket_type():
    """Неправильный тип закрывающей скобки"""
    assert is_correct_bracket_seq("(]") is False
    assert is_correct_bracket_seq("{)") is False
    assert is_correct_bracket_seq("[}") is False
    assert is_correct_bracket_seq("({)}") is False


def test_long_valid_sequence():
    """Длинная корректная последовательность (проверка O(n) времени и памяти)"""
    long_seq = "({[({}[])]}){}[]()"
    assert is_correct_bracket_seq(long_seq) is True


def test_long_invalid_sequence():
    """Длинная некорректная последовательность"""
    long_invalid = "({[)]}"
    assert is_correct_bracket_seq(long_invalid) is False