"""Tests for algorithm challenges."""

import pytest
from challenges.algorithms import (
    bubble_sort, merge_sort, quick_sort, binary_search,
    fibonacci, factorial, power,
    longest_common_subsequence, coin_change, max_subarray_sum, climb_stairs,
    two_sum, valid_parentheses, rotate_array, max_profit,
)


class TestSorting:
    def test_bubble_sort(self):
        assert bubble_sort([64, 34, 25, 12, 22, 11, 90]) == [11, 12, 22, 25, 34, 64, 90]
        assert bubble_sort([]) == []
        assert bubble_sort([1]) == [1]
        assert bubble_sort([3, 2, 1]) == [1, 2, 3]

    def test_merge_sort(self):
        assert merge_sort([38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]
        assert merge_sort([]) == []
        assert merge_sort([1]) == [1]

    def test_quick_sort(self):
        assert quick_sort([10, 7, 8, 9, 1, 5]) == [1, 5, 7, 8, 9, 10]
        assert quick_sort([]) == []
        assert quick_sort([5, 5, 5]) == [5, 5, 5]

    def test_sort_does_not_mutate(self):
        original = [3, 1, 2]
        bubble_sort(original)
        assert original == [3, 1, 2]
        merge_sort(original)
        assert original == [3, 1, 2]
        quick_sort(original)
        assert original == [3, 1, 2]


class TestSearching:
    def test_binary_search_found(self):
        assert binary_search([1, 3, 5, 7, 9, 11], 7) == 3
        assert binary_search([1, 3, 5, 7, 9, 11], 1) == 0
        assert binary_search([1, 3, 5, 7, 9, 11], 11) == 5

    def test_binary_search_not_found(self):
        assert binary_search([1, 3, 5, 7, 9, 11], 4) == -1
        assert binary_search([], 1) == -1


class TestRecursion:
    def test_fibonacci(self):
        assert [fibonacci(i) for i in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
        assert fibonacci(0) == 0
        assert fibonacci(1) == 1

    def test_factorial(self):
        assert factorial(5) == 120
        assert factorial(0) == 1
        assert factorial(1) == 1
        with pytest.raises(ValueError):
            factorial(-1)

    def test_power(self):
        assert power(2, 10) == 1024
        assert power(3, 0) == 1
        assert power(2, -1) == 0.5


class TestDynamicProgramming:
    def test_longest_common_subsequence(self):
        assert longest_common_subsequence("ABCBDAB", "BDCAB") == "BCAB"
        assert longest_common_subsequence("abc", "def") == ""
        assert longest_common_subsequence("abc", "abc") == "abc"

    def test_coin_change(self):
        assert coin_change([1, 5, 10, 25], 30) == 2
        assert coin_change([2], 3) == -1
        assert coin_change([1], 0) == 0

    def test_max_subarray_sum(self):
        assert max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
        assert max_subarray_sum([-1, -2, -3]) == -1
        assert max_subarray_sum([1, 2, 3]) == 6
        assert max_subarray_sum([]) == 0

    def test_climb_stairs(self):
        assert climb_stairs(1) == 1
        assert climb_stairs(2) == 2
        assert climb_stairs(3) == 3
        assert climb_stairs(5) == 8


class TestInterviewPatterns:
    def test_two_sum(self):
        assert two_sum([2, 7, 11, 15], 9) == (0, 1)
        assert two_sum([3, 2, 4], 6) == (1, 2)
        assert two_sum([1, 2], 10) is None

    def test_valid_parentheses(self):
        assert valid_parentheses("()[]{}") is True
        assert valid_parentheses("([)]") is False
        assert valid_parentheses("{[]}") is True
        assert valid_parentheses("") is True
        assert valid_parentheses("(") is False

    def test_rotate_array(self):
        assert rotate_array([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
        assert rotate_array([1, 2, 3], 0) == [1, 2, 3]
        assert rotate_array([], 5) == []

    def test_max_profit(self):
        assert max_profit([7, 1, 5, 3, 6, 4]) == 5
        assert max_profit([7, 6, 4, 3, 1]) == 0
        assert max_profit([]) == 0
