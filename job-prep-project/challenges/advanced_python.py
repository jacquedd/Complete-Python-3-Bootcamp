"""
Advanced Python - Job Interview Challenges
Topics: decorators, generators, comprehensions, context managers, closures
"""

import functools
import time


# --- DECORATORS ---

def timer(func):
    """Decorator that prints the execution time of a function.

    >>> @timer
    ... def slow():
    ...     return sum(range(100000))
    >>> result = slow()  # prints timing info
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper


def memoize(func):
    """Decorator that caches function results.

    >>> @memoize
    ... def fib(n):
    ...     if n < 2:
    ...         return n
    ...     return fib(n-1) + fib(n-2)
    >>> fib(10)
    55
    >>> fib(30)
    832040
    """
    cache = {}

    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return wrapper

    # Allow access to cache for testing
    wrapper.cache = cache

    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    wrapper.cache = cache
    return wrapper


def retry(max_attempts: int = 3, delay: float = 0.1):
    """Decorator factory that retries a function on exception.

    >>> call_count = 0
    >>> @retry(max_attempts=3, delay=0)
    ... def flaky():
    ...     global call_count
    ...     call_count += 1
    ...     if call_count < 3:
    ...         raise ValueError("not yet")
    ...     return "ok"
    >>> flaky()
    'ok'
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        time.sleep(delay)
            raise last_exception
        return wrapper
    return decorator


def validate_types(**type_hints):
    """Decorator factory that validates argument types at runtime.

    >>> @validate_types(x=int, y=int)
    ... def add(x, y):
    ...     return x + y
    >>> add(1, 2)
    3
    >>> add("a", "b")
    Traceback (most recent call last):
        ...
    TypeError: Argument 'x' must be <class 'int'>, got <class 'str'>
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            import inspect
            sig = inspect.signature(func)
            bound = sig.bind(*args, **kwargs)
            bound.apply_defaults()
            for name, expected_type in type_hints.items():
                if name in bound.arguments:
                    value = bound.arguments[name]
                    if not isinstance(value, expected_type):
                        raise TypeError(
                            f"Argument '{name}' must be {expected_type}, "
                            f"got {type(value)}"
                        )
            return func(*args, **kwargs)
        return wrapper
    return decorator


# --- GENERATORS ---

def fibonacci_gen(limit: int = None):
    """Generator that yields Fibonacci numbers up to an optional limit.

    >>> list(fibonacci_gen(50))
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    a, b = 0, 1
    while limit is None or a <= limit:
        yield a
        a, b = b, a + b


def prime_gen(limit: int = None):
    """Generator that yields prime numbers up to an optional limit.

    >>> list(prime_gen(30))
    [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    """
    def is_prime(n):
        if n < 2:
            return False
        if n < 4:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    n = 2
    while limit is None or n <= limit:
        if is_prime(n):
            yield n
        n += 1


def sliding_window(iterable, size: int):
    """Generator that yields sliding windows of given size.

    >>> list(sliding_window([1, 2, 3, 4, 5], 3))
    [(1, 2, 3), (2, 3, 4), (3, 4, 5)]
    """
    from collections import deque
    it = iter(iterable)
    window = deque(maxlen=size)
    for _ in range(size):
        window.append(next(it))
    yield tuple(window)
    for item in it:
        window.append(item)
        yield tuple(window)


def batch_generator(iterable, batch_size: int):
    """Generator that yields batches from an iterable.

    >>> list(batch_generator(range(7), 3))
    [[0, 1, 2], [3, 4, 5], [6]]
    """
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == batch_size:
            yield batch
            batch = []
    if batch:
        yield batch


# --- COMPREHENSIONS ---

def matrix_transpose(matrix: list) -> list:
    """Transpose a matrix using list comprehension.

    >>> matrix_transpose([[1, 2, 3], [4, 5, 6]])
    [[1, 4], [2, 5], [3, 6]]
    """
    return [[row[i] for row in matrix] for i in range(len(matrix[0]))]


def flatten_dict(d: dict, parent_key: str = "", sep: str = ".") -> dict:
    """Flatten a nested dictionary with dot-separated keys.

    >>> flatten_dict({"a": {"b": 1, "c": {"d": 2}}, "e": 3})
    {'a.b': 1, 'a.c.d': 2, 'e': 3}
    """
    items = {}
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.update(flatten_dict(v, new_key, sep))
        else:
            items[new_key] = v
    return items


# --- CONTEXT MANAGERS ---

class Timer:
    """Context manager that measures elapsed time.

    >>> with Timer() as t:
    ...     _ = sum(range(100000))
    >>> t.elapsed >= 0
    True
    """

    def __init__(self):
        self.elapsed = None

    def __enter__(self):
        self._start = time.perf_counter()
        return self

    def __exit__(self, *args):
        self.elapsed = time.perf_counter() - self._start
        return False


class FileTransaction:
    """Context manager that writes to a temp file and renames on success.
    If an exception occurs, the original file is preserved.
    """

    def __init__(self, filepath: str):
        self.filepath = filepath
        self.temp_path = filepath + ".tmp"
        self._file = None

    def __enter__(self):
        self._file = open(self.temp_path, "w")
        return self._file

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._file.close()
        import os
        if exc_type is None:
            os.replace(self.temp_path, self.filepath)
        else:
            os.remove(self.temp_path)
        return False


# --- CLOSURES ---

def make_counter(start: int = 0):
    """Create a counter closure.

    >>> counter = make_counter(10)
    >>> counter()
    10
    >>> counter()
    11
    >>> counter()
    12
    """
    count = [start]

    def counter():
        val = count[0]
        count[0] += 1
        return val

    return counter


def make_accumulator(initial: float = 0):
    """Create an accumulator closure.

    >>> acc = make_accumulator(100)
    >>> acc(10)
    110
    >>> acc(-20)
    90
    >>> acc(5)
    95
    """
    total = [initial]

    def accumulate(amount):
        total[0] += amount
        return total[0]

    return accumulate
