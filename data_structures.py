from typing import Any, Optional, List


class ArrayStructure:
    """
    Simple wrapper around Python's list to highlight array-like operations.
    """

    def __init__(self):
        self.data: List[Any] = []

    def insert(self, index: int, value: Any) -> None:
        if index < 0 or index > len(self.data):
            raise IndexError("Index out of bounds")
        self.data.insert(index, value)

    def delete(self, index: int) -> Any:
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of bounds")
        return self.data.pop(index)

    def access(self, index: int) -> Any:
        if index < 0 or index >= len(self.data):
            raise IndexError("Index out of bounds")
        return self.data[index]

    def __len__(self) -> int:
        return len(self.data)


class MatrixStructure:
    """
    Simple 2D matrix using a list of lists.
    """

    def __init__(self, rows: int, cols: int, default: Any = 0):
        self.rows = rows
        self.cols = cols
        self.data = [[default for _ in range(cols)] for _ in range(rows)]

    def access(self, r: int, c: int) -> Any:
        if not (0 <= r < self.rows and 0 <= c < self.cols):
            raise IndexError("Index out of bounds")
        return self.data[r][c]

    def update(self, r: int, c: int, value: Any) -> None:
        if not (0 <= r < self.rows and 0 <= c < self.cols):
            raise IndexError("Index out of bounds")
        self.data[r][c] = value


class StackArray:
    """
    Stack implemented on top of a Python list.
    Top of the stack is the end of the list.
    """

    def __init__(self):
        self.data: List[Any] = []

    def push(self, value: Any) -> None:
        self.data.append(value)

    def pop(self) -> Any:
        if not self.data:
            raise IndexError("Pop from empty stack")
        return self.data.pop()

    def peek(self) -> Any:
        if not self.data:
            raise IndexError("Peek from empty stack")
        return self.data[-1]

    def is_empty(self) -> bool:
        return len(self.data) == 0


class QueueArray:
    """
    Queue implemented using a circular buffer on top of a list.
    This keeps enqueue and dequeue operations O(1) on average.
    """

    def __init__(self, capacity: int = 16):
        self.capacity = max(1, capacity)
        self.data: List[Optional[Any]] = [None] * self.capacity
        self.head = 0
        self.tail = 0
        self.size = 0

    def _grow(self) -> None:
        new_capacity = self.capacity * 2
        new_data: List[Optional[Any]] = [None] * new_capacity
        for i in range(self.size):
            new_data[i] = self.data[(self.head + i) % self.capacity]
        self.data = new_data
        self.capacity = new_capacity
        self.head = 0
        self.tail = self.size

    def enqueue(self, value: Any) -> None:
        if self.size == self.capacity:
            self._grow()
        self.data[self.tail] = value
        self.tail = (self.tail + 1) % self.capacity
        self.size += 1

    def dequeue(self) -> Any:
        if self.size == 0:
            raise IndexError("Dequeue from empty queue")
        value = self.data[self.head]
        self.data[self.head] = None
        self.head = (self.head + 1) % self.capacity
        self.size -= 1
        return value

    def is_empty(self) -> bool:
        return self.size == 0

    def __len__(self) -> int:
        return self.size


class LinkedListNode:
    def __init__(self, value: Any, nxt: Optional["LinkedListNode"] = None):
        self.value = value
        self.next = nxt


class SinglyLinkedList:
    """
    Basic singly linked list with insertion, deletion, and traversal.
    """

    def __init__(self):
        self.head: Optional[LinkedListNode] = None

    def insert_front(self, value: Any) -> None:
        new_node = LinkedListNode(value, self.head)
        self.head = new_node

    def insert_back(self, value: Any) -> None:
        new_node = LinkedListNode(value)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def delete_value(self, value: Any) -> bool:
        """
        Delete the first node with the given value.
        Returns True if a node was deleted.
        """
        prev = None
        curr = self.head
        while curr:
            if curr.value == value:
                if prev is None:
                    self.head = curr.next
                else:
                    prev.next = curr.next
                return True
            prev = curr
            curr = curr.next
        return False

    def traverse(self) -> list:
        result = []
        curr = self.head
        while curr:
            result.append(curr.value)
            curr = curr.next
        return result


class TreeNode:
    """
    Simple rooted tree node where each node can have many children.
    """

    def __init__(self, value: Any):
        self.value = value
        self.children: list["TreeNode"] = []

    def add_child(self, child: "TreeNode") -> None:
        self.children.append(child)
