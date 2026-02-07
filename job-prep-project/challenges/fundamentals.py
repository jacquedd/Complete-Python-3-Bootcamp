"""
Python Fundamentals - Job Interview Challenges
Topics: data types, strings, lists, dictionaries, tuples, sets
"""


# --- STRING CHALLENGES ---

def reverse_string(s: str) -> str:
    """Reverse a string without using slicing shorthand ([::-1]).

    >>> reverse_string("hello")
    'olleh'
    >>> reverse_string("")
    ''
    """
    result = []
    for char in s:
        result.insert(0, char)
    return "".join(result)


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring spaces).

    >>> is_palindrome("racecar")
    True
    >>> is_palindrome("A man a plan a canal Panama")
    True
    >>> is_palindrome("hello")
    False
    """
    cleaned = s.replace(" ", "").lower()
    return cleaned == cleaned[::-1]


def count_vowels(s: str) -> int:
    """Count the number of vowels in a string.

    >>> count_vowels("hello world")
    3
    >>> count_vowels("aeiou")
    5
    """
    return sum(1 for c in s.lower() if c in "aeiou")


def first_non_repeating_char(s: str) -> str | None:
    """Find the first non-repeating character in a string.

    >>> first_non_repeating_char("aabbc")
    'c'
    >>> first_non_repeating_char("aabb")
    >>> first_non_repeating_char("stress")
    't'
    """
    counts = {}
    for c in s:
        counts[c] = counts.get(c, 0) + 1
    for c in s:
        if counts[c] == 1:
            return c
    return None


def is_anagram(s1: str, s2: str) -> bool:
    """Check if two strings are anagrams of each other (case-insensitive).

    >>> is_anagram("listen", "silent")
    True
    >>> is_anagram("hello", "world")
    False
    """
    return sorted(s1.lower()) == sorted(s2.lower())


# --- LIST CHALLENGES ---

def flatten_list(nested: list) -> list:
    """Flatten a nested list of arbitrary depth.

    >>> flatten_list([1, [2, [3, 4], 5], 6])
    [1, 2, 3, 4, 5, 6]
    >>> flatten_list([[1, 2], [3, [4, [5]]]])
    [1, 2, 3, 4, 5]
    """
    result = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


def remove_duplicates_preserve_order(lst: list) -> list:
    """Remove duplicates from a list while preserving order.

    >>> remove_duplicates_preserve_order([1, 3, 2, 3, 1, 4, 2])
    [1, 3, 2, 4]
    """
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def chunk_list(lst: list, size: int) -> list:
    """Split a list into chunks of the given size.

    >>> chunk_list([1, 2, 3, 4, 5], 2)
    [[1, 2], [3, 4], [5]]
    >>> chunk_list([1, 2, 3], 5)
    [[1, 2, 3]]
    """
    return [lst[i:i + size] for i in range(0, len(lst), size)]


def find_missing_number(nums: list) -> int:
    """Given a list of n-1 integers in range [0, n], find the missing number.

    >>> find_missing_number([0, 1, 3])
    2
    >>> find_missing_number([0, 1, 2, 4, 5])
    3
    """
    n = len(nums) + 1
    expected = n * (n - 1) // 2
    return expected - sum(nums)


# Replaced by version taking n
def find_missing_number_v2(nums: list, n: int) -> int:
    """Find the missing number using XOR (no overflow risk).

    >>> find_missing_number_v2([0, 1, 3], 4)
    2
    """
    xor_all = 0
    for i in range(n):
        xor_all ^= i
    for num in nums:
        xor_all ^= num
    return xor_all


# --- DICTIONARY CHALLENGES ---

def invert_dict(d: dict) -> dict:
    """Invert a dictionary (swap keys and values). Assumes values are unique.

    >>> invert_dict({'a': 1, 'b': 2})
    {1: 'a', 2: 'b'}
    """
    return {v: k for k, v in d.items()}


def merge_dicts_sum(d1: dict, d2: dict) -> dict:
    """Merge two dicts, summing values for shared keys.

    >>> merge_dicts_sum({'a': 1, 'b': 2}, {'b': 3, 'c': 4})
    {'a': 1, 'b': 5, 'c': 4}
    """
    result = dict(d1)
    for k, v in d2.items():
        result[k] = result.get(k, 0) + v
    return result


def word_frequency(text: str) -> dict:
    """Count frequency of each word in a text (case-insensitive).

    >>> word_frequency("the cat sat on the mat")
    {'the': 2, 'cat': 1, 'sat': 1, 'on': 1, 'mat': 1}
    """
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def group_by_key(pairs: list) -> dict:
    """Group a list of (key, value) tuples into a dict of lists.

    >>> group_by_key([('a', 1), ('b', 2), ('a', 3)])
    {'a': [1, 3], 'b': [2]}
    """
    result = {}
    for k, v in pairs:
        result.setdefault(k, []).append(v)
    return result


# --- SET / TUPLE CHALLENGES ---

def unique_intersection(lst1: list, lst2: list) -> list:
    """Return sorted list of unique elements present in both lists.

    >>> unique_intersection([1, 2, 2, 3], [2, 3, 4])
    [2, 3]
    """
    return sorted(set(lst1) & set(lst2))


def symmetric_difference(lst1: list, lst2: list) -> list:
    """Return sorted list of elements in either list but not both.

    >>> symmetric_difference([1, 2, 3], [2, 3, 4])
    [1, 4]
    """
    return sorted(set(lst1) ^ set(lst2))
