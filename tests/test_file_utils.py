"""Comprehensive tests for the file_utils module."""

import json
import tempfile
from pathlib import Path

import pytest

from src.utils.file_utils import (
    copy_file,
    ensure_directory,
    find_files_by_extension,
    get_extension,
    get_file_info,
    get_file_size,
    list_files,
    read_json,
    read_lines,
    read_text,
    safe_delete,
    write_json,
    write_text,
)


@pytest.fixture
def tmp_dir():
    """Create a temporary directory for tests."""
    with tempfile.TemporaryDirectory() as d:
        yield Path(d)


class TestReadText:
    def test_read_existing_file(self, tmp_dir):
        filepath = tmp_dir / "test.txt"
        filepath.write_text("hello world", encoding="utf-8")
        assert read_text(filepath) == "hello world"

    def test_read_nonexistent_file(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            read_text(tmp_dir / "missing.txt")

    def test_read_unicode(self, tmp_dir):
        filepath = tmp_dir / "unicode.txt"
        filepath.write_text("hello \u4e16\u754c", encoding="utf-8")
        assert read_text(filepath) == "hello \u4e16\u754c"


class TestWriteText:
    def test_write_new_file(self, tmp_dir):
        filepath = tmp_dir / "output.txt"
        write_text(filepath, "content")
        assert filepath.read_text(encoding="utf-8") == "content"

    def test_write_overwrites(self, tmp_dir):
        filepath = tmp_dir / "output.txt"
        write_text(filepath, "first")
        write_text(filepath, "second")
        assert filepath.read_text(encoding="utf-8") == "second"

    def test_write_append(self, tmp_dir):
        filepath = tmp_dir / "output.txt"
        write_text(filepath, "hello")
        write_text(filepath, " world", append=True)
        assert filepath.read_text(encoding="utf-8") == "hello world"

    def test_write_creates_parent_dirs(self, tmp_dir):
        filepath = tmp_dir / "sub" / "dir" / "file.txt"
        write_text(filepath, "nested")
        assert filepath.read_text(encoding="utf-8") == "nested"


class TestReadJson:
    def test_read_json_file(self, tmp_dir):
        filepath = tmp_dir / "data.json"
        filepath.write_text('{"key": "value"}', encoding="utf-8")
        assert read_json(filepath) == {"key": "value"}

    def test_read_json_array(self, tmp_dir):
        filepath = tmp_dir / "list.json"
        filepath.write_text("[1, 2, 3]", encoding="utf-8")
        assert read_json(filepath) == [1, 2, 3]

    def test_read_nonexistent_json(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            read_json(tmp_dir / "missing.json")

    def test_read_invalid_json(self, tmp_dir):
        filepath = tmp_dir / "bad.json"
        filepath.write_text("not valid json{{{", encoding="utf-8")
        with pytest.raises(ValueError, match="Invalid JSON"):
            read_json(filepath)


class TestWriteJson:
    def test_write_json_dict(self, tmp_dir):
        filepath = tmp_dir / "out.json"
        write_json(filepath, {"name": "test", "value": 42})
        content = json.loads(filepath.read_text(encoding="utf-8"))
        assert content == {"name": "test", "value": 42}

    def test_write_json_creates_dirs(self, tmp_dir):
        filepath = tmp_dir / "nested" / "dir" / "data.json"
        write_json(filepath, [1, 2, 3])
        assert json.loads(filepath.read_text(encoding="utf-8")) == [1, 2, 3]

    def test_write_json_non_serializable(self, tmp_dir):
        filepath = tmp_dir / "bad.json"
        with pytest.raises(TypeError, match="not JSON serializable"):
            write_json(filepath, {1, 2, 3})


class TestListFiles:
    def test_list_all(self, tmp_dir):
        (tmp_dir / "a.txt").touch()
        (tmp_dir / "b.py").touch()
        (tmp_dir / "c.txt").touch()
        files = list_files(tmp_dir)
        assert len(files) == 3

    def test_list_with_pattern(self, tmp_dir):
        (tmp_dir / "a.txt").touch()
        (tmp_dir / "b.py").touch()
        files = list_files(tmp_dir, pattern="*.txt")
        assert len(files) == 1
        assert files[0].name == "a.txt"

    def test_list_recursive(self, tmp_dir):
        sub = tmp_dir / "sub"
        sub.mkdir()
        (tmp_dir / "a.txt").touch()
        (sub / "b.txt").touch()
        files = list_files(tmp_dir, pattern="*.txt", recursive=True)
        assert len(files) == 2

    def test_list_nonexistent_dir(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            list_files(tmp_dir / "missing")

    def test_list_not_a_directory(self, tmp_dir):
        filepath = tmp_dir / "file.txt"
        filepath.touch()
        with pytest.raises(NotADirectoryError):
            list_files(filepath)


class TestGetFileSize:
    def test_get_size(self, tmp_dir):
        filepath = tmp_dir / "test.txt"
        filepath.write_text("12345", encoding="utf-8")
        assert get_file_size(filepath) == 5

    def test_get_size_nonexistent(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            get_file_size(tmp_dir / "missing.txt")


class TestGetExtension:
    def test_txt_extension(self):
        assert get_extension("file.txt") == "txt"

    def test_py_extension(self):
        assert get_extension("/path/to/script.py") == "py"

    def test_no_extension(self):
        assert get_extension("noext") == ""

    def test_multiple_dots(self):
        assert get_extension("archive.tar.gz") == "gz"


class TestEnsureDirectory:
    def test_creates_new_dir(self, tmp_dir):
        new_dir = tmp_dir / "new" / "nested"
        result = ensure_directory(new_dir)
        assert result.exists()
        assert result.is_dir()

    def test_existing_dir_no_error(self, tmp_dir):
        result = ensure_directory(tmp_dir)
        assert result == tmp_dir


class TestSafeDelete:
    def test_delete_existing(self, tmp_dir):
        filepath = tmp_dir / "to_delete.txt"
        filepath.touch()
        assert safe_delete(filepath) is True
        assert not filepath.exists()

    def test_delete_nonexistent(self, tmp_dir):
        assert safe_delete(tmp_dir / "missing.txt") is False

    def test_delete_directory_returns_false(self, tmp_dir):
        sub = tmp_dir / "subdir"
        sub.mkdir()
        assert safe_delete(sub) is False


class TestCopyFile:
    def test_copy(self, tmp_dir):
        src = tmp_dir / "source.txt"
        src.write_text("content", encoding="utf-8")
        dst = tmp_dir / "dest.txt"
        result = copy_file(src, dst)
        assert result.read_text(encoding="utf-8") == "content"

    def test_copy_creates_parent_dirs(self, tmp_dir):
        src = tmp_dir / "source.txt"
        src.write_text("data", encoding="utf-8")
        dst = tmp_dir / "nested" / "dir" / "copy.txt"
        result = copy_file(src, dst)
        assert result.read_text(encoding="utf-8") == "data"

    def test_copy_nonexistent_source(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            copy_file(tmp_dir / "missing.txt", tmp_dir / "dest.txt")


class TestReadLines:
    def test_read_lines(self, tmp_dir):
        filepath = tmp_dir / "lines.txt"
        filepath.write_text("line1\nline2\nline3", encoding="utf-8")
        assert read_lines(filepath) == ["line1", "line2", "line3"]

    def test_read_lines_strip(self, tmp_dir):
        filepath = tmp_dir / "lines.txt"
        filepath.write_text("  line1  \n  line2  ", encoding="utf-8")
        assert read_lines(filepath, strip=True) == ["line1", "line2"]

    def test_read_lines_no_strip(self, tmp_dir):
        filepath = tmp_dir / "lines.txt"
        filepath.write_text("  line1  \n  line2  ", encoding="utf-8")
        result = read_lines(filepath, strip=False)
        assert result == ["  line1  ", "  line2  "]


class TestFindFilesByExtension:
    def test_find_py_files(self, tmp_dir):
        (tmp_dir / "a.py").touch()
        (tmp_dir / "b.txt").touch()
        sub = tmp_dir / "sub"
        sub.mkdir()
        (sub / "c.py").touch()
        result = find_files_by_extension(tmp_dir, ["py"])
        assert len(result) == 2

    def test_find_multiple_extensions(self, tmp_dir):
        (tmp_dir / "a.py").touch()
        (tmp_dir / "b.txt").touch()
        (tmp_dir / "c.md").touch()
        result = find_files_by_extension(tmp_dir, ["py", "txt"])
        assert len(result) == 2

    def test_non_recursive(self, tmp_dir):
        (tmp_dir / "a.py").touch()
        sub = tmp_dir / "sub"
        sub.mkdir()
        (sub / "b.py").touch()
        result = find_files_by_extension(tmp_dir, ["py"], recursive=False)
        assert len(result) == 1

    def test_nonexistent_dir(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            find_files_by_extension(tmp_dir / "missing", ["py"])

    def test_extension_with_dot(self, tmp_dir):
        (tmp_dir / "a.py").touch()
        result = find_files_by_extension(tmp_dir, [".py"])
        assert len(result) == 1


class TestGetFileInfo:
    def test_file_info(self, tmp_dir):
        filepath = tmp_dir / "test.txt"
        filepath.write_text("hello", encoding="utf-8")
        info = get_file_info(filepath)
        assert info["name"] == "test.txt"
        assert info["extension"] == "txt"
        assert info["size_bytes"] == 5
        assert info["is_file"] is True
        assert info["is_dir"] is False

    def test_dir_info(self, tmp_dir):
        info = get_file_info(tmp_dir)
        assert info["is_dir"] is True
        assert info["is_file"] is False

    def test_nonexistent(self, tmp_dir):
        with pytest.raises(FileNotFoundError):
            get_file_info(tmp_dir / "missing.txt")
