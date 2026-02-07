"""
Object-Oriented Programming - Job Interview Challenges
Topics: classes, inheritance, dunder methods, properties, design patterns
"""

from abc import ABC, abstractmethod


# --- CHALLENGE 1: Bank Account ---

class BankAccount:
    """A simple bank account with deposit, withdraw, and transfer.

    >>> acc = BankAccount("Alice", 100)
    >>> acc.deposit(50)
    150
    >>> acc.withdraw(30)
    120
    >>> acc.balance
    120
    """

    def __init__(self, owner: str, balance: float = 0):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        return self._balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        return self._balance

    def transfer(self, other: "BankAccount", amount: float) -> None:
        self.withdraw(amount)
        other.deposit(amount)

    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self._balance})"

    def __str__(self) -> str:
        return f"{self.owner}'s account: ${self._balance:.2f}"


# --- CHALLENGE 2: Shape Hierarchy ---

class Shape(ABC):
    """Abstract base class for geometric shapes."""

    @abstractmethod
    def area(self) -> float:
        pass

    @abstractmethod
    def perimeter(self) -> float:
        pass

    def __eq__(self, other):
        if not isinstance(other, Shape):
            return NotImplemented
        return self.area() == other.area()

    def __lt__(self, other):
        if not isinstance(other, Shape):
            return NotImplemented
        return self.area() < other.area()


class Rectangle(Shape):
    """A rectangle defined by width and height.

    >>> r = Rectangle(3, 4)
    >>> r.area()
    12
    >>> r.perimeter()
    14
    """

    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)

    def __repr__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


class Circle(Shape):
    """A circle defined by radius.

    >>> import math
    >>> c = Circle(5)
    >>> round(c.area(), 2)
    78.54
    >>> round(c.perimeter(), 2)
    31.42
    """

    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        import math
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        import math
        return 2 * math.pi * self.radius

    def __repr__(self):
        return f"Circle(radius={self.radius})"


class Square(Rectangle):
    """A square is a special rectangle.

    >>> s = Square(5)
    >>> s.area()
    25
    >>> s.perimeter()
    20
    """

    def __init__(self, side: float):
        super().__init__(side, side)

    def __repr__(self):
        return f"Square(side={self.width})"


# --- CHALLENGE 3: Linked List ---

class Node:
    """A node in a singly linked list."""

    def __init__(self, data, next_node=None):
        self.data = data
        self.next = next_node

    def __repr__(self):
        return f"Node({self.data!r})"


class LinkedList:
    """A singly linked list implementation.

    >>> ll = LinkedList()
    >>> ll.append(1)
    >>> ll.append(2)
    >>> ll.append(3)
    >>> list(ll)
    [1, 2, 3]
    >>> len(ll)
    3
    >>> ll.reverse()
    >>> list(ll)
    [3, 2, 1]
    """

    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, data) -> None:
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, data) -> None:
        self.head = Node(data, self.head)
        self._size += 1

    def delete(self, data) -> bool:
        if not self.head:
            return False
        if self.head.data == data:
            self.head = self.head.next
            self._size -= 1
            return True
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, data) -> Node | None:
        current = self.head
        while current:
            if current.data == data:
                return current
            current = current.next
        return None

    def reverse(self) -> None:
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def __len__(self) -> int:
        return self._size

    def __iter__(self):
        current = self.head
        while current:
            yield current.data
            current = current.next

    def __repr__(self) -> str:
        return f"LinkedList({list(self)})"


# --- CHALLENGE 4: Stack and Queue ---

class Stack:
    """Stack implementation (LIFO).

    >>> s = Stack()
    >>> s.push(1)
    >>> s.push(2)
    >>> s.pop()
    2
    >>> s.peek()
    1
    """

    def __init__(self):
        self._items = []

    def push(self, item) -> None:
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def __len__(self) -> int:
        return len(self._items)


class Queue:
    """Queue implementation (FIFO) using two stacks for O(1) amortized operations.

    >>> q = Queue()
    >>> q.enqueue(1)
    >>> q.enqueue(2)
    >>> q.dequeue()
    1
    >>> q.peek()
    2
    """

    def __init__(self):
        self._in_stack = []
        self._out_stack = []

    def enqueue(self, item) -> None:
        self._in_stack.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        if not self._out_stack:
            while self._in_stack:
                self._out_stack.append(self._in_stack.pop())
        return self._out_stack.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek at empty queue")
        if not self._out_stack:
            while self._in_stack:
                self._out_stack.append(self._in_stack.pop())
        return self._out_stack[-1]

    def is_empty(self) -> bool:
        return len(self._in_stack) == 0 and len(self._out_stack) == 0

    def __len__(self) -> int:
        return len(self._in_stack) + len(self._out_stack)


# --- CHALLENGE 5: Singleton Pattern ---

class Singleton:
    """Singleton pattern using __new__.

    >>> a = Singleton()
    >>> b = Singleton()
    >>> a is b
    True
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
