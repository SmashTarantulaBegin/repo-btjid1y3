"""Comprehensive tests for the string_utils module."""

import pytest

from src.string_utils import (
    camel_to_snake,
    capitalize_words,
    count_consonants,
    count_vowels,
    extract_emails,
    find_between,
    is_palindrome,
    reverse,
    slugify,
    snake_to_camel,
    truncate,
    wrap_text,
)


class TestReverse:
    def test_reverse_word(self):
        assert reverse("hello") == "olleh"

    def test_reverse_empty(self):
        assert reverse("") == ""

    def test_reverse_single_char(self):
        assert reverse("a") == "a"

    def test_reverse_palindrome(self):
        assert reverse("racecar") == "racecar"


class TestIsPalindrome:
    def test_palindrome_simple(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_palindrome_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama") is True

    def test_palindrome_with_punctuation(self):
        assert is_palindrome("Was it a car or a cat I saw?") is True

    def test_empty_string(self):
        assert is_palindrome("") is True


class TestCapitalizeWords:
    def test_capitalize(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("python") == "Python"

    def test_empty_string(self):
        assert capitalize_words("") == ""


class TestCountVowels:
    def test_all_vowels(self):
        assert count_vowels("aeiou") == 5

    def test_no_vowels(self):
        assert count_vowels("xyz") == 0

    def test_mixed(self):
        assert count_vowels("hello") == 2

    def test_uppercase(self):
        assert count_vowels("HELLO") == 2

    def test_empty(self):
        assert count_vowels("") == 0


class TestCountConsonants:
    def test_all_consonants(self):
        assert count_consonants("bcdfg") == 5

    def test_no_consonants(self):
        assert count_consonants("aeiou") == 0

    def test_mixed(self):
        assert count_consonants("hello") == 3

    def test_with_numbers(self):
        assert count_consonants("h3llo") == 3

    def test_empty(self):
        assert count_consonants("") == 0


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_exact_length(self):
        assert truncate("hello", 5) == "hello"

    def test_custom_suffix(self):
        assert truncate("hello world", 8, suffix="--") == "hello --"

    def test_negative_max_length_raises(self):
        with pytest.raises(ValueError, match="max_length must be non-negative"):
            truncate("hello", -1)

    def test_max_length_shorter_than_suffix(self):
        result = truncate("hello world", 2)
        assert len(result) <= 2


class TestSlugify:
    def test_basic(self):
        assert slugify("Hello World") == "hello-world"

    def test_special_chars(self):
        assert slugify("Hello, World!") == "hello-world"

    def test_multiple_spaces(self):
        assert slugify("hello   world") == "hello-world"

    def test_underscores(self):
        assert slugify("hello_world") == "hello-world"

    def test_leading_trailing_hyphens(self):
        assert slugify(" -hello- ") == "hello"


class TestExtractEmails:
    def test_single_email(self):
        assert extract_emails("Contact me at user@example.com") == ["user@example.com"]

    def test_multiple_emails(self):
        text = "Send to a@b.com or c@d.org"
        result = extract_emails(text)
        assert "a@b.com" in result
        assert "c@d.org" in result

    def test_no_emails(self):
        assert extract_emails("no emails here") == []


class TestWrapText:
    def test_short_text(self):
        assert wrap_text("hello", width=80) == "hello"

    def test_wrapping(self):
        text = "a " * 50
        result = wrap_text(text.strip(), width=20)
        lines = result.split("\n")
        assert all(len(line) <= 20 for line in lines)

    def test_single_word_longer_than_width(self):
        result = wrap_text("superlongword next", width=5)
        assert "superlongword" in result

    def test_zero_width_raises(self):
        with pytest.raises(ValueError, match="Width must be positive"):
            wrap_text("hello", width=0)

    def test_negative_width_raises(self):
        with pytest.raises(ValueError, match="Width must be positive"):
            wrap_text("hello", width=-5)


class TestCamelToSnake:
    def test_camel_case(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_pascal_case(self):
        assert camel_to_snake("PascalCase") == "pascal_case"

    def test_consecutive_upper(self):
        assert camel_to_snake("getHTTPResponse") == "get_http_response"

    def test_already_snake(self):
        assert camel_to_snake("already_snake") == "already_snake"

    def test_single_word(self):
        assert camel_to_snake("word") == "word"


class TestSnakeToCamel:
    def test_to_camel(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_to_pascal(self):
        assert snake_to_camel("hello_world", pascal=True) == "HelloWorld"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_single_word_pascal(self):
        assert snake_to_camel("hello", pascal=True) == "Hello"


class TestFindBetween:
    def test_found(self):
        assert find_between("hello [world] end", "[", "]") == "world"

    def test_start_not_found(self):
        assert find_between("hello world", "[", "]") is None

    def test_end_not_found(self):
        assert find_between("hello [world", "[", "]") is None

    def test_empty_between(self):
        assert find_between("hello [] end", "[", "]") == ""

    def test_multiple_matches_returns_first(self):
        assert find_between("[first][second]", "[", "]") == "first"
