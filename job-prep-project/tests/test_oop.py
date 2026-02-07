"""Tests for OOP challenges."""

import pytest
from challenges.oop_challenges import (
    BankAccount, Rectangle, Circle, Square,
    LinkedList, Stack, Queue, Singleton,
)


class TestBankAccount:
    def test_create_account(self):
        acc = BankAccount("Alice", 100)
        assert acc.owner == "Alice"
        assert acc.balance == 100

    def test_deposit(self):
        acc = BankAccount("Alice", 100)
        assert acc.deposit(50) == 150
        assert acc.balance == 150

    def test_withdraw(self):
        acc = BankAccount("Alice", 100)
        assert acc.withdraw(30) == 70
        assert acc.balance == 70

    def test_withdraw_insufficient_funds(self):
        acc = BankAccount("Alice", 100)
        with pytest.raises(ValueError, match="Insufficient funds"):
            acc.withdraw(200)

    def test_deposit_negative(self):
        acc = BankAccount("Alice", 100)
        with pytest.raises(ValueError):
            acc.deposit(-10)

    def test_transfer(self):
        acc1 = BankAccount("Alice", 100)
        acc2 = BankAccount("Bob", 50)
        acc1.transfer(acc2, 30)
        assert acc1.balance == 70
        assert acc2.balance == 80

    def test_str_repr(self):
        acc = BankAccount("Alice", 100)
        assert "Alice" in str(acc)
        assert "BankAccount" in repr(acc)


class TestShapes:
    def test_rectangle(self):
        r = Rectangle(3, 4)
        assert r.area() == 12
        assert r.perimeter() == 14

    def test_circle(self):
        c = Circle(5)
        assert round(c.area(), 2) == 78.54
        assert round(c.perimeter(), 2) == 31.42

    def test_square(self):
        s = Square(5)
        assert s.area() == 25
        assert s.perimeter() == 20

    def test_shape_comparison(self):
        r = Rectangle(3, 4)  # area = 12
        s = Square(3)  # area = 9
        assert s < r
        assert not r < s

    def test_shape_equality(self):
        r = Rectangle(3, 4)  # area = 12
        s = Square(2)  # area = 4
        assert r != s


class TestLinkedList:
    def test_append_and_iterate(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert list(ll) == [1, 2, 3]

    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(1)
        ll.prepend(2)
        assert list(ll) == [2, 1]

    def test_len(self):
        ll = LinkedList()
        assert len(ll) == 0
        ll.append(1)
        ll.append(2)
        assert len(ll) == 2

    def test_delete(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.delete(2) is True
        assert list(ll) == [1, 3]
        assert len(ll) == 2

    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.delete(1)
        assert list(ll) == [2]

    def test_delete_not_found(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.delete(99) is False

    def test_find(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.find(2).data == 2
        assert ll.find(99) is None

    def test_reverse(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.reverse()
        assert list(ll) == [3, 2, 1]


class TestStack:
    def test_push_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push(42)
        assert s.peek() == 42
        assert len(s) == 1

    def test_empty_pop(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.pop()

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        s.push(1)
        assert s.is_empty() is False


class TestQueue:
    def test_enqueue_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.dequeue() == 1
        assert q.dequeue() == 2
        assert q.dequeue() == 3

    def test_peek(self):
        q = Queue()
        q.enqueue(42)
        assert q.peek() == 42
        assert len(q) == 1

    def test_empty_dequeue(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.dequeue()

    def test_interleaved_operations(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.dequeue() == 1
        q.enqueue(3)
        assert q.dequeue() == 2
        assert q.dequeue() == 3


class TestSingleton:
    def test_singleton(self):
        # Reset singleton state for test isolation
        Singleton._instance = None
        a = Singleton()
        b = Singleton()
        assert a is b
