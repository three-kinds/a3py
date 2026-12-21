# a3py

English | [简体中文](README_ZH.md)

`a3py` is a lightweight, fully type-annotated Python toolkit that simplifies everyday coding tasks, improves JSON serialization and human-readable formatting, and provides practical design patterns.

- **Python**: 3.11+
- **License**: [MIT](LICENSE)

## 1. Features

### Simplified (`a3py.simplified`)

- **case**: Convert between `snake_case` and `CamelCase`, with smart handling of acronyms (`HTTPRequest` ↔ `http_request`).
- **datetime**: Convert between `date`/`datetime`, strings, and timestamps; iterate over date ranges; build start/end-of-day datetimes.
- **env**: Read typed environment variables (`str`, `int`, `bool`) with safe fallbacks.
- **hashlib**: One-line MD5 / SHA-1 / SHA-256 / SHA-384 / SHA-512 hashing for strings.

### Improved (`a3py.improved`)

- **json**: Fast JSON serialization/deserialization powered by [ujson](https://github.com/ultrajson/ultrajson).
- **readable**: Format byte sizes (`1.0MB`) and durations (`1.5m`, `2.0h`) into human-readable strings.

### Practical (`a3py.practical`)

- **dynamic**: Discover all subclasses of a base class in a module and import attributes by dotted path.
- **singleton_meta**: Thread-safe singleton metaclass implemented with double-checked locking.

## 2. Installation

```bash
pip install a3py
```

Or with [uv](https://docs.astral.sh/uv/):

```bash
uv add a3py
```

## 3. Quick Start

### Simplified

```python
import os
from datetime import date

from a3py.simplified.case import camel2snake, snake2camel
from a3py.simplified.datetime import date2str, date_range
from a3py.simplified.env import get_bool, get_int
from a3py.simplified.hashlib import hash_sha256

assert snake2camel("phone_number") == "PhoneNumber"
assert camel2snake("HTTPRequest") == "http_request"
assert date2str(date(2019, 10, 3)) == "2019-10-03"
assert len(list(date_range(date(2024, 1, 1), date(2024, 1, 3)))) == 3
assert hash_sha256("123456").startswith("8d969eef")

os.environ["PORT"] = "8080"
os.environ["DEBUG"] = "true"
assert get_int("PORT", default=80) == 8080
assert get_bool("DEBUG", default=False) is True
assert get_int("MISSING", default=42) == 42
```

### Improved

```python
from a3py.improved.json import fast_dumps, fast_loads
from a3py.improved.readable import get_readable_duration, get_readable_size

assert fast_dumps([1, 2, 3]) == "[1,2,3]"
assert fast_loads('{"a": 1}') == {"a": 1}
assert get_readable_size(1024 * 1024) == "1.0MB"
assert get_readable_duration(90) == "1.5m"
```

### Practical

```python
from a3py.improved.json import fast_dumps
from a3py.practical.dynamic import import_string
from a3py.practical.singleton_meta import SingletonMeta


class Service(metaclass=SingletonMeta):
    pass


assert Service() is Service()
assert import_string("a3py.improved.json.fast_dumps") is fast_dumps
```

## 4. API Reference

### `a3py.simplified.case`

| Function | Description |
| --- | --- |
| `snake2camel(snake: str) -> str` | Convert `snake_case` to `CamelCase`, preserving inner capitalization. |
| `camel2snake(camel: str) -> str` | Convert `CamelCase` to `snake_case`, keeping acronyms as single words. |

### `a3py.simplified.datetime`

| Function | Description |
| --- | --- |
| `datetime2str(target_datetime, str_format=...) -> str` | Format a `datetime` (default `"%Y-%m-%d %H:%M:%S"`). |
| `str2datetime(str_datetime, str_format=...) -> datetime` | Parse a string into a `datetime`. |
| `date2str(target_date, str_format=...) -> str` | Format a `date` (default `"%Y-%m-%d"`). |
| `str2date(str_date, str_format=...) -> date` | Parse a string into a `date`. |
| `date2datetime(target_date) -> datetime` | Convert a `date` to a midnight `datetime`. |
| `timestamp2datetime(timestamp) -> datetime` | Convert a Unix timestamp to a local `datetime`. |
| `datetime2timestamp(target_datetime) -> int` | Convert a `datetime` to an integer Unix timestamp. |
| `date_range(first_date, last_date) -> Iterator[date]` | Yield dates in ascending order (inclusive). |
| `date_range_reversed(last_date, first_date) -> Iterator[date]` | Yield dates in descending order (inclusive). |
| `build_first_datetime(day=None) -> datetime` | Start of the given day (`00:00:00.000000`, defaults to today). |
| `build_last_datetime(day=None) -> datetime` | End of the given day (`23:59:59.999999`, defaults to today). |

### `a3py.simplified.env`

| Function | Description |
| --- | --- |
| `get_str(key, default=None) -> str \| None` | Read a string variable (treats `"None"` as unset). |
| `get_int(key, default=None) -> int \| None` | Read an integer variable, falling back to `default` on failure. |
| `get_bool(key, default=None) -> bool \| None` | Read a boolean variable (`true/t/1/yes/y/on`, case-insensitive). |

### `a3py.simplified.hashlib`

| Function | Description |
| --- | --- |
| `hash_md5(raw) / hash_sha1(raw)` | Return the hex digest of a UTF-8 string. |
| `hash_sha256(raw) / hash_sha384(raw) / hash_sha512(raw)` | Return the hex digest of a UTF-8 string. |

### `a3py.improved.json`

| Function | Description |
| --- | --- |
| `fast_loads(str_json: str \| bytes \| bytearray) -> JsonType` | Deserialize JSON using `ujson`. |
| `fast_dumps(obj, ensure_ascii=False, **kwargs) -> str` | Serialize JSON using `ujson` (supports `indent`, `sort_keys`, etc.). |

### `a3py.improved.readable`

| Function | Description |
| --- | --- |
| `get_readable_size(size, round_number=2) -> str` | Format bytes into `B` / `KB` / `MB` / `GB` / `TB` / `PB`. |
| `get_readable_duration(seconds, round_number=2) -> str` | Format seconds into `s` / `m` / `h` / `d`. |

### `a3py.practical.dynamic` & `a3py.practical.singleton_meta`

| Function / Class | Description |
| --- | --- |
| `find_all_subclasses(module, base_class) -> list[type[T]]` | Find unique subclasses of `base_class` in a module (or module path). |
| `import_string(dotted_path: str) -> Any` | Import an attribute/class from a dotted path. |
| `SingletonMeta` | Metaclass ensuring one thread-safe instance per class. |

## 5. Development

This project uses [uv](https://docs.astral.sh/uv/) for dependency management and [poethepoet](https://poethepoet.natn.io/) (`poe`) for task running:

```bash
# Install dependencies
uv sync

# Format code and pyproject.toml
uv run poe format

# Run linter (ruff) and type checker (mypy)
uv run poe lint

# Run tests on Python 3.11 - 3.15
uv run poe test-all

# Generate coverage report and open in browser
uv run poe coverage

# Clean and build distributions
uv run poe build
```
