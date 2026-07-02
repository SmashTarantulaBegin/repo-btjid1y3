"""Comprehensive tests for the collections utility module."""

import pytest

from src.utils.collections import (
    chunk,
    compact,
    count_by,
    deep_merge,
    drop,
    find_first,
    flatten,
    group_by,
    interleave,
    partition,
    take,
    unique,
    zip_with_index,
)


class TestFlatten:
    def test_flat_list(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested_list(self):
        assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]

    def test_empty_list(self):
        assert flatten([]) == []

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2]], [[3]]]) == [1, 2, 3]

    def test_mixed_types(self):
        assert flatten([1, ["a", "b"], [True]]) == [1, "a", "b", True]


class TestChunk:
    def test_even_chunks(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_chunks(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_chunk_size_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_chunk_size_one(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty_list(self):
        assert chunk([], 3) == []

    def test_invalid_size_raises(self):
        with pytest.raises(ValueError):
            chunk([1, 2, 3], 0)

    def test_negative_size_raises(self):
        with pytest.raises(ValueError):
            chunk([1, 2, 3], -1)


class TestUnique:
    def test_duplicates(self):
        assert unique([1, 2, 2, 3, 3, 3]) == [1, 2, 3]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_empty(self):
        assert unique([]) == []

    def test_strings(self):
        assert unique(["a", "b", "a", "c"]) == ["a", "b", "c"]


class TestGroupBy:
    def test_group_by_length(self):
        result = group_by(["cat", "dog", "fish", "ant"], len)
        assert result == {3: ["cat", "dog", "ant"], 4: ["fish"]}

    def test_group_by_parity(self):
        result = group_by([1, 2, 3, 4, 5], lambda x: x % 2)
        assert result == {1: [1, 3, 5], 0: [2, 4]}

    def test_empty_list(self):
        result = group_by([], lambda x: x)
        assert result == {}


class TestPartition:
    def test_partition_evens_odds(self):
        evens, odds = partition([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
        assert evens == [2, 4]
        assert odds == [1, 3, 5]

    def test_all_true(self):
        true_part, false_part = partition([2, 4, 6], lambda x: x % 2 == 0)
        assert true_part == [2, 4, 6]
        assert false_part == []

    def test_empty_list(self):
        true_part, false_part = partition([], lambda x: x > 0)
        assert true_part == []
        assert false_part == []


class TestTake:
    def test_take_some(self):
        assert take([1, 2, 3, 4, 5], 3) == [1, 2, 3]

    def test_take_more_than_length(self):
        assert take([1, 2], 5) == [1, 2]

    def test_take_zero(self):
        assert take([1, 2, 3], 0) == []

    def test_take_from_empty(self):
        assert take([], 3) == []


class TestDrop:
    def test_drop_some(self):
        assert drop([1, 2, 3, 4, 5], 2) == [3, 4, 5]

    def test_drop_all(self):
        assert drop([1, 2, 3], 5) == []

    def test_drop_zero(self):
        assert drop([1, 2, 3], 0) == [1, 2, 3]

    def test_drop_from_empty(self):
        assert drop([], 3) == []


class TestZipWithIndex:
    def test_basic(self):
        assert zip_with_index(["a", "b", "c"]) == [(0, "a"), (1, "b"), (2, "c")]

    def test_empty(self):
        assert zip_with_index([]) == []


class TestFindFirst:
    def test_found(self):
        assert find_first([1, 2, 3, 4], lambda x: x > 2) == 3

    def test_not_found(self):
        assert find_first([1, 2, 3], lambda x: x > 10) is None

    def test_empty_list(self):
        assert find_first([], lambda x: True) is None

    def test_first_match(self):
        assert find_first([5, 3, 7, 1], lambda x: x < 4) == 3


class TestCountBy:
    def test_count_by_parity(self):
        result = count_by([1, 2, 3, 4, 5], lambda x: "even" if x % 2 == 0 else "odd")
        assert result == {"odd": 3, "even": 2}

    def test_count_by_length(self):
        result = count_by(["hi", "hey", "hello", "yo"], len)
        assert result == {2: 2, 3: 1, 5: 1}

    def test_empty(self):
        result = count_by([], lambda x: x)
        assert result == {}


class TestInterleave:
    def test_equal_length(self):
        assert interleave([1, 2, 3], ["a", "b", "c"]) == [1, "a", 2, "b", 3, "c"]

    def test_first_longer(self):
        assert interleave([1, 2, 3, 4], ["a", "b"]) == [1, "a", 2, "b", 3, 4]

    def test_second_longer(self):
        assert interleave([1], ["a", "b", "c"]) == [1, "a", "b", "c"]

    def test_both_empty(self):
        assert interleave([], []) == []

    def test_first_empty(self):
        assert interleave([], [1, 2]) == [1, 2]


class TestCompact:
    def test_remove_falsy(self):
        assert compact([0, 1, False, 2, "", 3, None]) == [1, 2, 3]

    def test_no_falsy(self):
        assert compact([1, 2, 3]) == [1, 2, 3]

    def test_all_falsy(self):
        assert compact([0, False, None, ""]) == []

    def test_empty(self):
        assert compact([]) == []


class TestDeepMerge:
    def test_simple_merge(self):
        result = deep_merge({"a": 1}, {"b": 2})
        assert result == {"a": 1, "b": 2}

    def test_overwrite(self):
        result = deep_merge({"a": 1}, {"a": 2})
        assert result == {"a": 2}

    def test_nested_merge(self):
        dict1 = {"a": {"b": 1, "c": 2}}
        dict2 = {"a": {"c": 3, "d": 4}}
        result = deep_merge(dict1, dict2)
        assert result == {"a": {"b": 1, "c": 3, "d": 4}}

    def test_nested_non_dict_overwrite(self):
        result = deep_merge({"a": {"b": 1}}, {"a": "string"})
        assert result == {"a": "string"}

    def test_empty_dicts(self):
        assert deep_merge({}, {}) == {}

    def test_does_not_mutate_original(self):
        original = {"a": 1}
        deep_merge(original, {"b": 2})
        assert original == {"a": 1}
