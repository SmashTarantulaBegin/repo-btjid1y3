"""String manipulation utilities."""

import re
from typing import List, Optional


def reverse(s: str) -> str:
    """Reverse a string."""
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Check if a string is a palindrome (case-insensitive, ignoring non-alphanumeric)."""
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def capitalize_words(s: str) -> str:
    """Capitalize the first letter of each word."""
    return " ".join(word.capitalize() for word in s.split())


def count_vowels(s: str) -> int:
    """Count the number of vowels in a string."""
    return sum(1 for char in s.lower() if char in "aeiou")


def count_consonants(s: str) -> int:
    """Count the number of consonants in a string."""
    return sum(1 for char in s.lower() if char.isalpha() and char not in "aeiou")


def truncate(s: str, max_length: int, suffix: str = "...") -> str:
    """Truncate a string to max_length, appending suffix if truncated."""
    if max_length < 0:
        raise ValueError("max_length must be non-negative")
    if len(s) <= max_length:
        return s
    if max_length < len(suffix):
        return s[:max_length]
    return s[: max_length - len(suffix)] + suffix


def slugify(s: str) -> str:
    """Convert a string to a URL-friendly slug."""
    s = s.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[\s_]+", "-", s)
    s = re.sub(r"-+", "-", s)
    return s.strip("-")


def extract_emails(text: str) -> List[str]:
    """Extract all email addresses from text."""
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    return re.findall(pattern, text)


def wrap_text(text: str, width: int = 80) -> str:
    """Wrap text to specified width."""
    if width <= 0:
        raise ValueError("Width must be positive")
    words = text.split()
    lines: List[str] = []
    current_line: List[str] = []
    current_length = 0

    for word in words:
        if current_length + len(word) + len(current_line) > width:
            lines.append(" ".join(current_line))
            current_line = [word]
            current_length = len(word)
        else:
            current_line.append(word)
            current_length += len(word)

    if current_line:
        lines.append(" ".join(current_line))

    return "\n".join(lines)


def camel_to_snake(name: str) -> str:
    """Convert camelCase or PascalCase to snake_case."""
    s1 = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s1).lower()


def snake_to_camel(name: str, pascal: bool = False) -> str:
    """Convert snake_case to camelCase (or PascalCase if pascal=True)."""
    components = name.split("_")
    if pascal:
        return "".join(x.capitalize() for x in components)
    return components[0] + "".join(x.capitalize() for x in components[1:])


def find_between(s: str, start: str, end: str) -> Optional[str]:
    """Find the substring between start and end markers."""
    start_idx = s.find(start)
    if start_idx == -1:
        return None
    start_idx += len(start)
    end_idx = s.find(end, start_idx)
    if end_idx == -1:
        return None
    return s[start_idx:end_idx]
