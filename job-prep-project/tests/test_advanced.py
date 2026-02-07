"""Tests for advanced Python challenges."""

import pytest
from challenges.advanced_python import (
    timer, memoize, retry, validate_types,
    fibonacci_gen, prime_gen, sliding_window, batch_generator,
    matrix_transpose, flatten_dict,
    Timer, make_counter, make_accumulator,
)


class TestDecorators:
    def test_timer(self, capsys):
        @timer
        def add(a, b):
            return a + b

        result = add(1, 2)
        assert result == 3
        captured = capsys.readouterr()
        assert "add took" in captured.out

    def test_memoize(self):
        call_count = 0

        @memoize
        def fib(n):
            nonlocal call_count
            call_count += 1
            if n < 2:
                return n
            return fib(n - 1) + fib(n - 2)

        assert fib(10) == 55
        # With memoization, each value computed only once
        assert call_count == 11  # 0 through 10

    def test_memoize_caches(self):
        @memoize
        def square(x):
            return x * x

        assert square(5) == 25
        assert (5,) in square.cache

    def test_retry_succeeds(self):
        attempts = []

        @retry(max_attempts=3, delay=0)
        def flaky():
            attempts.append(1)
            if len(attempts) < 3:
                raise ValueError("not yet")
            return "ok"

        assert flaky() == "ok"
        assert len(attempts) == 3

    def test_retry_exhausted(self):
        @retry(max_attempts=2, delay=0)
        def always_fails():
            raise RuntimeError("fail")

        with pytest.raises(RuntimeError, match="fail"):
            always_fails()

    def test_validate_types(self):
        @validate_types(x=int, y=int)
        def add(x, y):
            return x + y

        assert add(1, 2) == 3
        with pytest.raises(TypeError):
            add("a", "b")


class TestGenerators:
    def test_fibonacci_gen(self):
        assert list(fibonacci_gen(50)) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    def test_prime_gen(self):
        assert list(prime_gen(30)) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

    def test_sliding_window(self):
        assert list(sliding_window([1, 2, 3, 4, 5], 3)) == [
            (1, 2, 3), (2, 3, 4), (3, 4, 5)
        ]

    def test_sliding_window_full(self):
        assert list(sliding_window([1, 2, 3], 3)) == [(1, 2, 3)]

    def test_batch_generator(self):
        assert list(batch_generator(range(7), 3)) == [[0, 1, 2], [3, 4, 5], [6]]

    def test_batch_generator_exact(self):
        assert list(batch_generator(range(6), 3)) == [[0, 1, 2], [3, 4, 5]]


class TestComprehensions:
    def test_matrix_transpose(self):
        assert matrix_transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]

    def test_flatten_dict(self):
        result = flatten_dict({"a": {"b": 1, "c": {"d": 2}}, "e": 3})
        assert result == {"a.b": 1, "a.c.d": 2, "e": 3}

    def test_flatten_dict_empty(self):
        assert flatten_dict({}) == {}


class TestContextManagers:
    def test_timer(self):
        with Timer() as t:
            _ = sum(range(100000))
        assert t.elapsed >= 0
        assert isinstance(t.elapsed, float)


class TestClosures:
    def test_make_counter(self):
        counter = make_counter(10)
        assert counter() == 10
        assert counter() == 11
        assert counter() == 12

    def test_make_counter_default(self):
        counter = make_counter()
        assert counter() == 0

    def test_make_accumulator(self):
        acc = make_accumulator(100)
        assert acc(10) == 110
        assert acc(-20) == 90
        assert acc(5) == 95

    def test_independent_accumulators(self):
        acc1 = make_accumulator(0)
        acc2 = make_accumulator(100)
        acc1(10)
        acc2(20)
        assert acc1(0) == 10
        assert acc2(0) == 120
