"""File handling utilities."""

import json
import shutil
from pathlib import Path
from typing import Any, Dict, List, Union


def read_text(filepath: Union[str, Path]) -> str:
    """Read and return the contents of a text file."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    return path.read_text(encoding="utf-8")


def write_text(filepath: Union[str, Path], content: str, append: bool = False) -> None:
    """Write content to a text file."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = "a" if append else "w"
    with open(path, mode, encoding="utf-8") as f:
        f.write(content)


def read_json(filepath: Union[str, Path]) -> Any:
    """Read and parse a JSON file."""
    content = read_text(filepath)
    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in file {filepath}: {e}") from e


def write_json(filepath: Union[str, Path], data: Any, indent: int = 2) -> None:
    """Write data to a JSON file."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=indent, ensure_ascii=False)
    except TypeError as e:
        raise TypeError(f"Data is not JSON serializable for file {filepath}: {e}") from e


def list_files(
    directory: Union[str, Path],
    pattern: str = "*",
    recursive: bool = False,
) -> List[Path]:
    """List files in a directory matching a pattern."""
    path = Path(directory)
    if not path.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")
    if not path.is_dir():
        raise NotADirectoryError(f"Not a directory: {directory}")
    if recursive:
        return sorted(path.rglob(pattern))
    return sorted(path.glob(pattern))


def get_file_size(filepath: Union[str, Path]) -> int:
    """Get the size of a file in bytes."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    return path.stat().st_size


def get_extension(filepath: Union[str, Path]) -> str:
    """Get the file extension (without the dot)."""
    return Path(filepath).suffix.lstrip(".")


def ensure_directory(directory: Union[str, Path]) -> Path:
    """Ensure a directory exists, creating it if necessary."""
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    return path


def safe_delete(filepath: Union[str, Path]) -> bool:
    """Safely delete a file if it exists. Returns True if deleted."""
    path = Path(filepath)
    try:
        if path.exists() and path.is_file():
            path.unlink()
            return True
    except OSError:
        return False
    return False


def copy_file(src: Union[str, Path], dst: Union[str, Path]) -> Path:
    """Copy a file from src to dst."""
    src_path = Path(src)
    dst_path = Path(dst)
    if not src_path.exists():
        raise FileNotFoundError(f"Source file not found: {src}")
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(str(src_path), str(dst_path))
    return dst_path


def read_lines(filepath: Union[str, Path], strip: bool = True) -> List[str]:
    """Read a file and return a list of lines."""
    content = read_text(filepath)
    lines = content.splitlines()
    if strip:
        return [line.strip() for line in lines]
    return lines


def find_files_by_extension(
    directory: Union[str, Path],
    extensions: List[str],
    recursive: bool = True,
) -> List[Path]:
    """Find files with specific extensions in a directory."""
    path = Path(directory)
    if not path.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")

    results: List[Path] = []
    for ext in extensions:
        ext = ext.lstrip(".")
        pattern = f"*.{ext}"
        if recursive:
            results.extend(path.rglob(pattern))
        else:
            results.extend(path.glob(pattern))
    return sorted(set(results))


def get_file_info(filepath: Union[str, Path]) -> Dict[str, Any]:
    """Get metadata about a file."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    stat = path.stat()
    return {
        "name": path.name,
        "extension": get_extension(path),
        "size_bytes": stat.st_size,
        "is_file": path.is_file(),
        "is_dir": path.is_dir(),
        "parent": str(path.parent),
    }
