"""
Algorithms & Problem Solving - Job Interview Challenges
Topics: sorting, searching, recursion, dynamic programming, common patterns
"""


# --- SORTING ---

def bubble_sort(arr: list) -> list:
    """Sort a list using bubble sort.

    >>> bubble_sort([64, 34, 25, 12, 22, 11, 90])
    [11, 12, 22, 25, 34, 64, 90]
    """
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def merge_sort(arr: list) -> list:
    """Sort a list using merge sort.

    >>> merge_sort([38, 27, 43, 3, 9, 82, 10])
    [3, 9, 10, 27, 38, 43, 82]
    """
    if len(arr) <= 1:
        return arr.copy()

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return _merge(left, right)


def _merge(left: list, right: list) -> list:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr: list) -> list:
    """Sort a list using quick sort.

    >>> quick_sort([10, 7, 8, 9, 1, 5])
    [1, 5, 7, 8, 9, 10]
    """
    if len(arr) <= 1:
        return arr.copy()

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)


# --- SEARCHING ---

def binary_search(arr: list, target) -> int:
    """Binary search on a sorted list. Returns index or -1 if not found.

    >>> binary_search([1, 3, 5, 7, 9, 11], 7)
    3
    >>> binary_search([1, 3, 5, 7, 9, 11], 4)
    -1
    """
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# --- RECURSION ---

def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number (0-indexed).

    >>> [fibonacci(i) for i in range(8)]
    [0, 1, 1, 2, 3, 5, 8, 13]
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def factorial(n: int) -> int:
    """Return n! using recursion.

    >>> factorial(5)
    120
    >>> factorial(0)
    1
    """
    if n < 0:
        raise ValueError("Factorial not defined for negative numbers")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def power(base: float, exp: int) -> float:
    """Calculate base^exp using fast exponentiation.

    >>> power(2, 10)
    1024
    >>> power(3, 0)
    1
    """
    if exp == 0:
        return 1
    if exp < 0:
        return 1 / power(base, -exp)
    if exp % 2 == 0:
        half = power(base, exp // 2)
        return half * half
    return base * power(base, exp - 1)


# --- DYNAMIC PROGRAMMING ---

def longest_common_subsequence(s1: str, s2: str) -> str:
    """Find the longest common subsequence of two strings.

    >>> longest_common_subsequence("ABCBDAB", "BDCAB")
    'BCAB'
    >>> longest_common_subsequence("abc", "def")
    ''
    """
    m, n = len(s1), len(s2)
    dp = [[""] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + s1[i - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1], key=len)

    return dp[m][n]


def coin_change(coins: list, amount: int) -> int:
    """Find minimum number of coins needed to make the amount. Returns -1 if impossible.

    >>> coin_change([1, 5, 10, 25], 30)
    2
    >>> coin_change([2], 3)
    -1
    """
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i and dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1

    return dp[amount] if dp[amount] != float("inf") else -1


def max_subarray_sum(arr: list) -> int:
    """Find the maximum sum of a contiguous subarray (Kadane's algorithm).

    >>> max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    6
    >>> max_subarray_sum([-1, -2, -3])
    -1
    """
    if not arr:
        return 0
    max_sum = current_sum = arr[0]
    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        max_sum = max(max_sum, current_sum)
    return max_sum


def climb_stairs(n: int) -> int:
    """Count ways to climb n stairs taking 1 or 2 steps at a time.

    >>> climb_stairs(3)
    3
    >>> climb_stairs(5)
    8
    """
    if n <= 2:
        return max(n, 0)
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


# --- COMMON INTERVIEW PATTERNS ---

def two_sum(nums: list, target: int) -> tuple | None:
    """Find two indices whose values sum to target.

    >>> two_sum([2, 7, 11, 15], 9)
    (0, 1)
    >>> two_sum([3, 2, 4], 6)
    (1, 2)
    """
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return (seen[complement], i)
        seen[num] = i
    return None


def valid_parentheses(s: str) -> bool:
    """Check if a string of brackets is properly balanced.

    >>> valid_parentheses("()[]{}")
    True
    >>> valid_parentheses("([)]")
    False
    >>> valid_parentheses("{[]}")
    True
    """
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
    return len(stack) == 0


def rotate_array(arr: list, k: int) -> list:
    """Rotate array to the right by k positions.

    >>> rotate_array([1, 2, 3, 4, 5], 2)
    [4, 5, 1, 2, 3]
    >>> rotate_array([1, 2, 3], 0)
    [1, 2, 3]
    """
    if not arr:
        return []
    k = k % len(arr)
    return arr[-k:] + arr[:-k] if k else arr.copy()


def max_profit(prices: list) -> int:
    """Best time to buy and sell stock (one transaction).

    >>> max_profit([7, 1, 5, 3, 6, 4])
    5
    >>> max_profit([7, 6, 4, 3, 1])
    0
    """
    if len(prices) < 2:
        return 0
    min_price = prices[0]
    best = 0
    for price in prices[1:]:
        best = max(best, price - min_price)
        min_price = min(min_price, price)
    return best
