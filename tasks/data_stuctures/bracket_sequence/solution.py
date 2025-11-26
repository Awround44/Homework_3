def is_correct_bracket_seq(sequence: str) -> bool:
    """
    Проверяет, является ли заданная скобочная последовательность правильной.

    Поддерживаются три вида скобок: (), [], {}.
    Пустая строка считается правильной.

    Args:
        sequence: строка, состоящая только из символов ()[]{}

    Returns:
        True — если последовательность корректна, иначе False
    """
    if not sequence:
        return True

    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    opening = set(pairs.values())

    for char in sequence:
        if char in opening:
            stack.append(char)
        else:
            # закрывающая скобка
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0