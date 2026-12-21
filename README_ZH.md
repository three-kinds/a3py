# a3py

[English](README.md) | 简体中文

`a3py` 是一个轻量、具备完整类型标注的 Python 工具包，致力于简化日常编码任务、提升 JSON 序列化与可读化格式化体验，并提供实用的设计模式。

- **Python**：3.11+
- **许可证**：[MIT](LICENSE)

## 1. 功能特性

### 简化日常开发（`a3py.simplified`）

- **case**：`snake_case` 与 `CamelCase` 互转，智能处理缩写词（`HTTPRequest` ↔ `http_request`）。
- **datetime**：`date`/`datetime`、字符串、时间戳互转；日期区间迭代；生成当天起止时间。
- **env**：读取带类型的环境变量（`str`、`int`、`bool`），支持安全的默认值回退。
- **hashlib**：一行代码计算字符串的 MD5 / SHA-1 / SHA-256 / SHA-384 / SHA-512 摘要。

### 改良与增强（`a3py.improved`）

- **json**：基于 [ujson](https://github.com/ultrajson/ultrajson) 的高性能 JSON 序列化与反序列化。
- **readable**：将字节大小（`1.0MB`）和时长（`1.5m`、`2.0h`）格式化为易读字符串。

### 实用模式（`a3py.practical`）

- **dynamic**：查找模块中指定基类的所有子类，支持通过点分路径动态导入对象。
- **singleton_meta**：基于双重检查锁（DCL）实现的线程安全单例元类。

## 2. 安装

```bash
pip install a3py
```

或使用 [uv](https://docs.astral.sh/uv/)：

```bash
uv add a3py
```

## 3. 快速上手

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

## 4. API 参考

### `a3py.simplified.case`

| 函数 | 说明 |
| --- | --- |
| `snake2camel(snake: str) -> str` | 将 `snake_case` 转为 `CamelCase`，保留单词内部大写。 |
| `camel2snake(camel: str) -> str` | 将 `CamelCase` 转为 `snake_case`，连续大写缩写词作为整体处理。 |

### `a3py.simplified.datetime`

| 函数 | 说明 |
| --- | --- |
| `datetime2str(target_datetime, str_format=...) -> str` | 格式化 `datetime`（默认 `"%Y-%m-%d %H:%M:%S"`）。 |
| `str2datetime(str_datetime, str_format=...) -> datetime` | 将字符串解析为 `datetime`。 |
| `date2str(target_date, str_format=...) -> str` | 格式化 `date`（默认 `"%Y-%m-%d"`）。 |
| `str2date(str_date, str_format=...) -> date` | 将字符串解析为 `date`。 |
| `date2datetime(target_date) -> datetime` | 将 `date` 转为当天零点的 `datetime`。 |
| `timestamp2datetime(timestamp) -> datetime` | 将 Unix 时间戳转为本地 `datetime`。 |
| `datetime2timestamp(target_datetime) -> int` | 将 `datetime` 转为整数 Unix 时间戳。 |
| `date_range(first_date, last_date) -> Iterator[date]` | 按升序迭代日期（包含起止日期）。 |
| `date_range_reversed(last_date, first_date) -> Iterator[date]` | 按降序迭代日期（包含起止日期）。 |
| `build_first_datetime(day=None) -> datetime` | 获取指定日期起点（`00:00:00.000000`，默认今天）。 |
| `build_last_datetime(day=None) -> datetime` | 获取指定日期终点（`23:59:59.999999`，默认今天）。 |

### `a3py.simplified.env`

| 函数 | 说明 |
| --- | --- |
| `get_str(key, default=None) -> str \| None` | 读取字符串环境变量（将 `"None"` 视为未设置）。 |
| `get_int(key, default=None) -> int \| None` | 读取整数环境变量，解析失败时返回 `default`。 |
| `get_bool(key, default=None) -> bool \| None` | 读取布尔环境变量（支持 `true/t/1/yes/y/on`，不区分大小写）。 |

### `a3py.simplified.hashlib`

| 函数 | 说明 |
| --- | --- |
| `hash_md5(raw) / hash_sha1(raw)` | 计算 UTF-8 字符串的十六进制摘要。 |
| `hash_sha256(raw) / hash_sha384(raw) / hash_sha512(raw)` | 计算 UTF-8 字符串的十六进制摘要。 |

### `a3py.improved.json`

| 函数 | 说明 |
| --- | --- |
| `fast_loads(str_json: str \| bytes \| bytearray) -> JsonType` | 使用 `ujson` 反序列化 JSON。 |
| `fast_dumps(obj, ensure_ascii=False, **kwargs) -> str` | 使用 `ujson` 序列化 JSON（支持 `indent`、`sort_keys` 等参数）。 |

### `a3py.improved.readable`

| 函数 | 说明 |
| --- | --- |
| `get_readable_size(size, round_number=2) -> str` | 将字节数格式化为 `B` / `KB` / `MB` / `GB` / `TB` / `PB`。 |
| `get_readable_duration(seconds, round_number=2) -> str` | 将秒数格式化为 `s` / `m` / `h` / `d`。 |

### `a3py.practical.dynamic` 与 `a3py.practical.singleton_meta`

| 函数 / 类 | 说明 |
| --- | --- |
| `find_all_subclasses(module, base_class) -> list[type[T]]` | 查找模块（或模块路径）中指定基类的所有去重子类。 |
| `import_string(dotted_path: str) -> Any` | 通过点分路径动态导入属性或类。 |
| `SingletonMeta` | 确保每个类只有一个实例的线程安全元类。 |

## 5. 开发指南

本项目使用 [uv](https://docs.astral.sh/uv/) 管理依赖，使用 [poethepoet](https://poethepoet.natn.io/)（`poe`）管理开发任务：

```bash
# 安装依赖
uv sync

# 格式化代码与 pyproject.toml
uv run poe format

# 运行代码检查（ruff）与类型检查（mypy）
uv run poe lint

# 在 Python 3.11 - 3.15 上运行单元测试
uv run poe test-all

# 生成覆盖率报告并在浏览器中打开
uv run poe coverage

# 清理并构建发布包
uv run poe build
```
