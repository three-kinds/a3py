import os

_TRUE_VALUES = frozenset({"true", "t", "1", "yes", "y", "on"})


def get_str(key: str, default: str | None = None) -> str | None:
    v = os.getenv(key)
    if v == "None":
        return default
    return v if v is not None else default


def get_int(key: str, default: int | None = None) -> int | None:
    v = get_str(key)
    if v is None:
        return default

    try:
        return int(v)
    except ValueError:
        return default


def get_bool(key: str, default: bool | None = None) -> bool | None:
    v = get_str(key)
    if v is None:
        return default

    normalized = v.strip().lower()
    if not normalized:
        return default
    return normalized in _TRUE_VALUES
