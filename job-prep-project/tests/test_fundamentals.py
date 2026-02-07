"""Tests for Python fundamentals challenges."""

import pytest
from challenges.fundamentals import (
    reverse_string, is_palindrome, count_vowels, first_non_repeating_char,
    is_anagram, flatten_list, remove_duplicates_preserve_order, chunk_list,
    find_missing_number, invert_dict, merge_dicts_sum, word_frequency,
    group_by_key, unique_intersection, symmetric_difference,
)


class TestStringChallenges:
    def test_reverse_string(self):
        assert reverse_string("hello") == "olleh"
        assert reverse_string("") == ""
        assert reverse_string("a") == "a"
        assert reverse_string("ab") == "ba"

    def test_is_palindrome(self):
        assert is_palindrome("racecar") is True
        assert is_palindrome("A man a plan a canal Panama") is True
        assert is_palindrome("hello") is False
        assert is_palindrome("") is True

    def test_count_vowels(self):
        assert count_vowels("hello world") == 3
        assert count_vowels("aeiou") == 5
        assert count_vowels("bcdfg") == 0
        assert count_vowels("AEIOU") == 5

    def test_first_non_repeating_char(self):
        assert first_non_repeating_char("aabbc") == "c"
        assert first_non_repeating_char("aabb") is None
        assert first_non_repeating_char("stress") == "t"
        assert first_non_repeating_char("a") == "a"

    def test_is_anagram(self):
        assert is_anagram("listen", "silent") is True
        assert is_anagram("hello", "world") is False
        assert is_anagram("Listen", "Silent") is True
        assert is_anagram("", "") is True


class TestListChallenges:
    def test_flatten_list(self):
        assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]
        assert flatten_list([[1, 2], [3, [4, [5]]]]) == [1, 2, 3, 4, 5]
        assert flatten_list([1, 2, 3]) == [1, 2, 3]
        assert flatten_list([]) == []

    def test_remove_duplicates_preserve_order(self):
        assert remove_duplicates_preserve_order([1, 3, 2, 3, 1, 4, 2]) == [1, 3, 2, 4]
        assert remove_duplicates_preserve_order([]) == []
        assert remove_duplicates_preserve_order([1, 1, 1]) == [1]

    def test_chunk_list(self):
        assert chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
        assert chunk_list([1, 2, 3], 5) == [[1, 2, 3]]
        assert chunk_list([], 3) == []

    def test_find_missing_number(self):
        assert find_missing_number([0, 1, 3]) == 2
        assert find_missing_number([0, 1, 2, 4, 5]) == 3
        assert find_missing_number([1, 2, 3]) == 0


class TestDictChallenges:
    def test_invert_dict(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}
        assert invert_dict({}) == {}

    def test_merge_dicts_sum(self):
        assert merge_dicts_sum({"a": 1, "b": 2}, {"b": 3, "c": 4}) == {"a": 1, "b": 5, "c": 4}
        assert merge_dicts_sum({}, {"a": 1}) == {"a": 1}

    def test_word_frequency(self):
        result = word_frequency("the cat sat on the mat")
        assert result == {"the": 2, "cat": 1, "sat": 1, "on": 1, "mat": 1}

    def test_group_by_key(self):
        assert group_by_key([("a", 1), ("b", 2), ("a", 3)]) == {"a": [1, 3], "b": [2]}


class TestSetChallenges:
    def test_unique_intersection(self):
        assert unique_intersection([1, 2, 2, 3], [2, 3, 4]) == [2, 3]
        assert unique_intersection([1, 2], [3, 4]) == []

    def test_symmetric_difference(self):
        assert symmetric_difference([1, 2, 3], [2, 3, 4]) == [1, 4]
        assert symmetric_difference([1, 2], [1, 2]) == []
