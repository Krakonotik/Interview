class Stack:
    """Реализация стека на основе списка."""
    def __init__(self):
        self._items = []

    def is_empty(self) -> bool:
        """Проверяет, пуст ли стек."""
        return len(self._items) == 0

    def push(self, item) -> None:
        """Добавляет элемент на вершину стека."""
        self._items.append(item)

    def pop(self):
        """Удаляет и возвращает верхний элемент стека."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Возвращает верхний элемент стека без удаления."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def size(self) -> int:
        """Возвращает количество элементов в стеке."""
        return len(self._items)


def are_brackets_balanced(bracket_string: str) -> bool:
    """
    Проверяет, сбалансированы ли скобки в строке.
    Поддерживаются скобки: (), [], {}.
    """
    # Соответствие закрывающих скобок открывающим
    matching = {')': '(', ']': '[', '}': '{'}
    stack = Stack()

    for ch in bracket_string:
        # Если символ - открывающая скобка, помещаем в стек
        if ch in '([{':
            stack.push(ch)
        # Если символ - закрывающая скобка
        elif ch in ')]}':
            # Если стек пуст или верхняя скобка не соответствует - дисбаланс
            if stack.is_empty() or stack.pop() != matching[ch]:
                return False
        # Все остальные символы игнорируем (по условию задачи их нет)

    # В конце стек должен быть пуст
    return stack.is_empty()


def main():
    user_input = input("Введите строку со скобками: ").strip()
    if are_brackets_balanced(user_input):
        print("Сбалансированно")
    else:
        print("Несбалансированно")


if __name__ == "__main__":
    main()
