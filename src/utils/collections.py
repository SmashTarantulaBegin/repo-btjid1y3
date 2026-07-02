"""Collection utility functions."""

from typing import Any, Callable, Dict, List, Optional, TypeVar

T = TypeVar("T")


def flatten(nested_list: List[Any]) -> List[Any]:
    """Flatten a nested list into a single-level list."""
    result: List[Any] = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(lst: List[T], size: int) -> List[List[T]]:
    """Split a list into chunks of a specified size."""
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def unique(lst: List[Any]) -> List[Any]:
    """Return unique elements preserving order."""
    seen: set = set()
    result: List[Any] = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_by(items: List[T], key_func: Callable[[T], Any]) -> Dict[Any, List[T]]:
    """Group items by a key function."""
    result: Dict[Any, List[T]] = {}
    for item in items:
        key = key_func(item)
        if key not in result:
            result[key] = []
        result[key].append(item)
    return result


def partition(lst: List[T], predicate: Callable[[T], bool]) -> tuple:
    """Split a list into two lists based on a predicate."""
    true_list: List[T] = []
    false_list: List[T] = []
    for item in lst:
        if predicate(item):
            true_list.append(item)
        else:
            false_list.append(item)
    return true_list, false_list


def take(lst: List[T], n: int) -> List[T]:
    """Take the first n elements from a list."""
    return lst[:n]


def drop(lst: List[T], n: int) -> List[T]:
    """Drop the first n elements from a list."""
    return lst[n:]


def zip_with_index(lst: List[T]) -> List[tuple]:
    """Pair each element with its index."""
    return list(enumerate(lst))


def find_first(lst: List[T], predicate: Callable[[T], bool]) -> Optional[T]:
    """Find the first element matching a predicate."""
    for item in lst:
        if predicate(item):
            return item
    return None


def count_by(items: List[T], key_func: Callable[[T], Any]) -> Dict[Any, int]:
    """Count items by a key function."""
    result: Dict[Any, int] = {}
    for item in items:
        key = key_func(item)
        result[key] = result.get(key, 0) + 1
    return result


def interleave(lst1: List[Any], lst2: List[Any]) -> List[Any]:
    """Interleave two lists."""
    result: List[Any] = []
    i, j = 0, 0
    while i < len(lst1) and j < len(lst2):
        result.append(lst1[i])
        result.append(lst2[j])
        i += 1
        j += 1
    result.extend(lst1[i:])
    result.extend(lst2[j:])
    return result


def compact(lst: List[Any]) -> List[Any]:
    """Remove None and falsy values from a list."""
    return [item for item in lst if item]


def deep_merge(dict1: Dict, dict2: Dict) -> Dict:
    """Deep merge two dictionaries."""
    result = dict1.copy()
    for key, value in dict2.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result
